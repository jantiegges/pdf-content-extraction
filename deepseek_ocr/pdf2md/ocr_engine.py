# OCR Engine module
"""
DeepSeek-OCR wrapper with vLLM backend support.

Uses native vLLM DeepSeek-OCR support (vLLM >= 0.11).
"""

import os
from pathlib import Path
from typing import List, Optional

from PIL import Image

from .config import ModelConfig


class OCREngine:
    """
    Wrapper for DeepSeek-OCR model inference using vLLM backend.
    
    Uses native vLLM support for DeepSeek-OCR (available in vLLM >= 0.11).
    """
    
    def __init__(self, model_config: ModelConfig):
        """
        Initialize OCR engine with model configuration.
        
        Args:
            model_config: Model configuration with name, size, cache_dir.
        """
        self.config = model_config
        self._llm = None
        self._sampling_params = None
        self._initialized = False
        
    def initialize(self) -> None:
        """
        Initialize the model and processor.
        
        This loads the model weights and configures the vLLM backend.
        Should be called once before processing images.
        
        Raises:
            RuntimeError: If vLLM or DeepSeek-OCR dependencies are not installed.
        """
        if self._initialized:
            return
        
        # IMPORTANT: Check for local model and set environment variables BEFORE importing vLLM
        # This is necessary because HuggingFace/vLLM cache environment variables at import time
        # model_path = self._resolve_model_path()
        os.environ['HF_HUB_OFFLINE'] = '1'
        os.environ['TRANSFORMERS_OFFLINE'] = '1'
        model_path = self.config.name
        
        # Import vLLM components with helpful error message
        try:
            from vllm import LLM, SamplingParams
            from vllm.model_executor.models.deepseek_ocr import NGramPerReqLogitsProcessor
        except ImportError as e:
            raise RuntimeError(
                f"vLLM with DeepSeek-OCR support is not installed.\n"
                f"Please install vLLM >= 0.11 with:\n"
                f"  pip install vllm\n"
                f"Original error: {e}"
            ) from e
        
        # Store for later use
        self._LLM = LLM
        self._SamplingParams = SamplingParams
        self._NGramLogitsProcessor = NGramPerReqLogitsProcessor
        
        # Initialize LLM with DeepSeek-OCR model
        self._llm = LLM(
            model=model_path,
            enable_prefix_caching=False,
            mm_processor_cache_gb=0,
            logits_processors=[NGramPerReqLogitsProcessor],
            trust_remote_code=True,
            download_dir=self.config.cache_dir,
            gpu_memory_utilization=0.9,
            max_model_len=8192,
        )
        
        # Configure sampling parameters with ngram processor args
        self._sampling_params = SamplingParams(
            temperature=0.0,
            max_tokens=8192,
            extra_args=dict(
                ngram_size=30,
                window_size=90,
                whitelist_token_ids={128821, 128822},  # <td>, </td>
            ),
            skip_special_tokens=False,
        )
        
        self._initialized = True
    
    def _resolve_model_path(self) -> str:
        """
        Resolve model path, checking for local model first.
        
        Checks if model exists in cache_dir:
        1. Direct path: cache_dir/models--{org}--{name}
        2. If found locally, sets HF_HUB_OFFLINE=1 for offline use
        3. If not found, returns the HuggingFace model name for download
        
        Returns:
            Local path if model exists, otherwise HuggingFace model name.
        """
        import logging
        logger = logging.getLogger(__name__)
        
        cache_dir = Path(self.config.cache_dir).resolve()
        
        # HuggingFace stores models as "models--{org}--{name}" in the hub cache
        # Format: deepseek-ai/DeepSeek-OCR -> models--deepseek-ai--DeepSeek-OCR
        model_name = self.config.name
        model_folder_name = f"models--{model_name.replace('/', '--')}"
        local_model_path = cache_dir / model_folder_name
        
        # Check if the model folder exists and contains model files
        if local_model_path.exists() and local_model_path.is_dir():
            # Check for snapshots folder which contains the actual model
            snapshots_dir = local_model_path / "snapshots"
            if snapshots_dir.exists():
                # Find the latest snapshot (there may be multiple versions)
                snapshot_dirs = [d for d in snapshots_dir.iterdir() if d.is_dir()]
                if snapshot_dirs:
                    # Use the most recently modified snapshot
                    latest_snapshot = max(snapshot_dirs, key=lambda d: d.stat().st_mtime)
                    # Check for model weights (safetensors or bin files)
                    has_weights = any(
                        f.name.endswith(('.safetensors', '.bin')) or 
                        f.name == 'model.safetensors.index.json'
                        for f in latest_snapshot.iterdir()
                    )
                    if has_weights:
                        logger.info(f"Found local model in: {latest_snapshot}")
                        # Set environment variables for offline mode
                        os.environ['HF_HUB_OFFLINE'] = '1'
                        os.environ['TRANSFORMERS_OFFLINE'] = '1'
                        # Set HF_HOME to our cache dir so vLLM finds the model
                        os.environ['HF_HOME'] = str(cache_dir)
                        os.environ['HUGGINGFACE_HUB_CACHE'] = str(cache_dir)
                        logger.info("Enabled offline mode (HF_HUB_OFFLINE=1)")
                        # Return the original model name - vLLM will find it in HF_HOME
                        return model_name
        
        # Also check if cache_dir directly contains the model (user may have 
        # cloned or extracted the model manually)
        direct_model_path = cache_dir / model_name.split('/')[-1]
        if direct_model_path.exists():
            has_weights = any(
                f.name.endswith(('.safetensors', '.bin'))
                for f in direct_model_path.iterdir() if f.is_file()
            )
            if has_weights:
                logger.info(f"Using local model from: {direct_model_path}")
                return str(direct_model_path)
        
        # Model not found locally, return HuggingFace name for download
        logger.info(f"Model not found locally in {cache_dir}, will download from HuggingFace")
        return model_name
    
    def process_image(self, image: Image.Image, prompt: str) -> str:
        """
        Process a single image with OCR.
        
        Args:
            image: PIL Image to process.
            prompt: Prompt to send with the image.
            
        Returns:
            Raw OCR output text.
            
        Raises:
            RuntimeError: If engine not initialized.
        """
        if not self._initialized:
            raise RuntimeError("OCR engine not initialized. Call initialize() first.")
        
        results = self.process_batch([image], prompt)
        return results[0] if results else ""
    
    def process_batch(self, images: List[Image.Image], prompt: str) -> List[str]:
        """
        Process multiple images in a batch.
        
        Args:
            images: List of PIL Images to process.
            prompt: Prompt to send with each image.
            
        Returns:
            List of raw OCR output texts.
        """
        if not self._initialized:
            raise RuntimeError("OCR engine not initialized. Call initialize() first.")
        
        # Prepare batch inputs using native vLLM format
        batch_inputs = []
        for image in images:
            # Ensure image is RGB
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            batch_inputs.append({
                "prompt": prompt,
                "multi_modal_data": {"image": image},
            })
        
        # Generate outputs
        outputs = self._llm.generate(batch_inputs, sampling_params=self._sampling_params)
        
        # Extract text from outputs
        results = []
        for output in outputs:
            text = output.outputs[0].text
            # Clean up end-of-sentence marker
            if '<｜end▁of▁sentence｜>' in text:
                text = text.replace('<｜end▁of▁sentence｜>', '')
            results.append(text)
        
        return results
    
    @property
    def is_initialized(self) -> bool:
        """Check if engine is initialized."""
        return self._initialized


class MockOCREngine:
    """
    Mock OCR engine for testing without GPU.
    
    Returns predefined responses for testing purposes.
    """
    
    def __init__(self, model_config: Optional[ModelConfig] = None):
        self.config = model_config
        self._initialized = False
        self._mock_response = ""
    
    def initialize(self) -> None:
        """Mock initialization."""
        self._initialized = True
    
    def set_mock_response(self, response: str) -> None:
        """Set the response to return for all process calls."""
        self._mock_response = response
    
    def process_image(self, image: Image.Image, prompt: str) -> str:
        """Return mock response."""
        return self._mock_response
    
    def process_batch(self, images: List[Image.Image], prompt: str) -> List[str]:
        """Return mock responses for each image."""
        return [self._mock_response] * len(images)
    
    @property
    def is_initialized(self) -> bool:
        return self._initialized
