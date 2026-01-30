#!/usr/bin/env python
"""
Entry point script for PDF to Markdown converter.

Usage:
    python run.py --input input/folder --output output/folder
    python run.py --config configs/tiny_fast.yaml
    python run.py --mode refinement --input input/attention
"""

import os
import sys
from pathlib import Path


def setup_offline_mode():
    """
    Check for local model and set offline environment variables.
    
    This MUST run before importing any HuggingFace/vLLM packages,
    as they cache environment variables at import time.
    """
    # Default model cache directory
    cache_dir = Path("./models").resolve()
    model_name = "deepseek-ai/DeepSeek-OCR"
    model_folder_name = f"models--{model_name.replace('/', '--')}"
    local_model_path = cache_dir / model_folder_name
    
    # Check if the model exists locally
    if local_model_path.exists() and local_model_path.is_dir():
        snapshots_dir = local_model_path / "snapshots"
        if snapshots_dir.exists():
            snapshot_dirs = [d for d in snapshots_dir.iterdir() if d.is_dir()]
            if snapshot_dirs:
                latest_snapshot = max(snapshot_dirs, key=lambda d: d.stat().st_mtime)
                # Check for model weights
                has_weights = any(
                    f.name.endswith(('.safetensors', '.bin')) or 
                    f.name == 'model.safetensors.index.json'
                    for f in latest_snapshot.iterdir()
                )
                if has_weights:
                    # Set environment variables for offline mode BEFORE any imports
                    os.environ['HF_HUB_OFFLINE'] = '1'
                    os.environ['TRANSFORMERS_OFFLINE'] = '1'
                    os.environ['HF_HOME'] = str(cache_dir)
                    os.environ['HUGGINGFACE_HUB_CACHE'] = str(cache_dir)
                    print(f"[Offline Mode] Using cached model from: {cache_dir}")


# Run offline setup BEFORE any other imports
# setup_offline_mode()

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from pdf2md.cli import main

if __name__ == "__main__":
    sys.exit(main())

