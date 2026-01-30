# Image filter module
"""
Relevance filtering for refinement mode using OCR model.
"""

from typing import List, Optional, Tuple

from PIL import Image

from .config import ContextStrategy
from .markdown_formatter import ImageRef
from .visualization import BoundingBoxVisualizer


class ImageRelevanceFilter:
    """
    Filter images by relevance using the OCR model.
    
    In refinement mode, each extracted image is re-analyzed to determine
    if it's content-relevant or metadata (logos, icons, decorations).
    
    Supports two context strategies:
    - "coordinates": Reference images by their coordinates in the prompt
    - "visual": Highlight the region with a colored border on the page
    """
    
    def __init__(
        self,
        ocr_engine,
        filter_prompt: str,
        context_strategy: ContextStrategy = "coordinates",
        contextual_filter_prompt: str = None,
        visual_filter_prompt: str = None,
        contextual_description_prompt: str = None,
        visual_description_prompt: str = None,
        highlight_color: Tuple[int, int, int] = (255, 0, 0),
        highlight_width: int = 5
    ):
        """
        Initialize the image filter.
        
        Args:
            ocr_engine: Initialized OCR engine for classification.
            filter_prompt: Prompt to use for image classification (legacy, cropped image).
            context_strategy: Strategy for context-aware classification ("coordinates" or "visual").
            contextual_filter_prompt: Prompt template for coordinate-based classification.
            visual_filter_prompt: Prompt for visual highlighting classification.
            contextual_description_prompt: Prompt template for coordinate-based description.
            visual_description_prompt: Prompt for visual highlighting description.
            highlight_color: RGB color for visual mode highlighting.
            highlight_width: Border width for visual mode highlighting.
        """
        self.ocr_engine = ocr_engine
        self.filter_prompt = filter_prompt
        self.context_strategy = context_strategy
        self.contextual_filter_prompt = contextual_filter_prompt
        self.visual_filter_prompt = visual_filter_prompt
        self.contextual_description_prompt = contextual_description_prompt
        self.visual_description_prompt = visual_description_prompt
        self.highlight_color = highlight_color
        self.highlight_width = highlight_width
        self._visualizer = BoundingBoxVisualizer()
    
    def classify(self, image: Image.Image) -> bool:
        """
        Classify a single image as relevant or metadata (legacy method, uses cropped image).
        
        Args:
            image: PIL Image to classify.
            
        Returns:
            True if image is relevant (should be kept), False if metadata.
        """
        result = self.ocr_engine.process_image(image, self.filter_prompt)
        return self._parse_classification_result(result)
    
    def classify_with_context(
        self,
        page_image: Image.Image,
        coords: List[int]
    ) -> bool:
        """
        Classify an image region using full page context.
        
        Uses the configured context_strategy to reference the image:
        - "coordinates": Includes bbox coordinates in the prompt
        - "visual": Draws a highlight around the region
        
        Args:
            page_image: Full page PIL Image.
            coords: [x1, y1, x2, y2] in 0-999 scale.
            
        Returns:
            True if image is relevant (should be kept), False if metadata.
        """
        if self.context_strategy == "visual":
            # Create highlighted version of the page
            highlighted = self._visualizer.highlight_region(
                page_image, coords, self.highlight_color, self.highlight_width
            )
            prompt = self.visual_filter_prompt or self.filter_prompt
            result = self.ocr_engine.process_image(highlighted, prompt)
        else:
            # Use coordinate-based prompt
            prompt = self.contextual_filter_prompt or self.filter_prompt
            # Format coordinates into prompt if placeholder exists
            if "{coords}" in prompt:
                coords_str = f"[[{coords[0]}, {coords[1]}, {coords[2]}, {coords[3]}]]"
                prompt = prompt.format(coords=coords_str)
            result = self.ocr_engine.process_image(page_image, prompt)
        
        return self._parse_classification_result(result)
    
    def _parse_classification_result(self, result: str) -> bool:
        """Parse OCR response to determine RELEVANT or METADATA."""
        result_lower = result.strip().lower()
        
        if "relevant" in result_lower:
            return True
        elif "metadata" in result_lower:
            return False
        else:
            # Default to keeping on ambiguous response
            return True
    
    def describe_image(self, image: Image.Image, description_prompt: str) -> str:
        """
        Generate a description of an image (legacy method, uses cropped image).
        
        Args:
            image: PIL Image to describe.
            description_prompt: Prompt to use for description generation.
            
        Returns:
            Description text from the model.
        """
        result = self.ocr_engine.process_image(image, description_prompt)
        return self._clean_description(result)
    
    def describe_with_context(
        self,
        page_image: Image.Image,
        coords: List[int],
        description_prompt: Optional[str] = None
    ) -> str:
        """
        Generate a description of an image using full page context.
        
        Uses the configured context_strategy to reference the image.
        
        Args:
            page_image: Full page PIL Image.
            coords: [x1, y1, x2, y2] in 0-999 scale.
            description_prompt: Optional override prompt.
            
        Returns:
            Description text from the model.
        """
        if self.context_strategy == "visual":
            # Create highlighted version of the page
            highlighted = self._visualizer.highlight_region(
                page_image, coords, self.highlight_color, self.highlight_width
            )
            prompt = description_prompt or self.visual_description_prompt or "<image>\nDescribe the highlighted image."
            result = self.ocr_engine.process_image(highlighted, prompt)
        else:
            # Use coordinate-based prompt
            prompt = description_prompt or self.contextual_description_prompt or "<image>\nDescribe the image at coordinates {coords}."
            # Format coordinates into prompt if placeholder exists
            if "{coords}" in prompt:
                coords_str = f"[[{coords[0]}, {coords[1]}, {coords[2]}, {coords[3]}]]"
                prompt = prompt.format(coords=coords_str)
            result = self.ocr_engine.process_image(page_image, prompt)
        
        return self._clean_description(result)
    
    def _clean_description(self, result: str) -> str:
        """Clean up description output, removing special tokens."""
        result = result.replace('<｜end▁of▁sentence｜>', '')
        result = result.strip()
        return result
    
    def filter_images(
        self,
        image_refs: List[ImageRef],
        source_image: Image.Image
    ) -> Tuple[List[int], List[ImageRef]]:
        """
        Filter a list of image references by relevance.
        
        Args:
            image_refs: List of ImageRef objects to filter.
            source_image: Original page image to crop regions from.
            
        Returns:
            Tuple of (kept_indices, kept_refs).
        """
        kept_indices = []
        kept_refs = []
        
        for idx, ref in enumerate(image_refs):
            # Only filter actual images (not titles, tables, etc.)
            if ref.label != "image":
                continue
            
            # Crop the image region
            if ref.coords and len(ref.coords) > 0:
                # Use first bounding box for classification
                coords = ref.coords[0]
                if len(coords) == 4:
                    try:
                        cropped = self._visualizer.crop_region(source_image, coords)
                        
                        # Classify the cropped region
                        is_relevant = self.classify(cropped)
                        
                        if is_relevant:
                            kept_indices.append(idx)
                            kept_refs.append(ref)
                    except Exception:
                        # On crop/classify failure, keep the image
                        kept_indices.append(idx)
                        kept_refs.append(ref)
                else:
                    # Invalid coords, keep the image
                    kept_indices.append(idx)
                    kept_refs.append(ref)
            else:
                # No coords, keep the image
                kept_indices.append(idx)
                kept_refs.append(ref)
        
        return kept_indices, kept_refs
    
    def filter_batch(
        self,
        image_refs_list: List[List[ImageRef]],
        source_images: List[Image.Image]
    ) -> List[Tuple[List[int], List[ImageRef]]]:
        """
        Filter multiple pages of image references.
        
        Args:
            image_refs_list: List of ImageRef lists, one per page.
            source_images: List of source page images.
            
        Returns:
            List of (kept_indices, kept_refs) tuples, one per page.
        """
        results = []
        
        for refs, source_img in zip(image_refs_list, source_images):
            result = self.filter_images(refs, source_img)
            results.append(result)
        
        return results


class MockImageFilter:
    """
    Mock filter for testing that keeps all images.
    
    Supports both legacy and context-aware methods.
    """
    
    def __init__(self, ocr_engine=None, filter_prompt: str = "", **kwargs):
        self.keep_all = True
        self.mock_description = "Mock image description"
        self.context_strategy = kwargs.get("context_strategy", "coordinates")
    
    def set_filter_result(self, keep_all: bool) -> None:
        """Set whether to keep or filter all images."""
        self.keep_all = keep_all
    
    def classify(self, image: Image.Image) -> bool:
        """Always returns self.keep_all."""
        return self.keep_all
    
    def classify_with_context(
        self,
        page_image: Image.Image,
        coords: List[int]
    ) -> bool:
        """Context-aware classification mock - returns self.keep_all."""
        return self.keep_all
    
    def set_mock_description(self, description: str) -> None:
        """Set the description to return for describe_image calls."""
        self.mock_description = description
    
    def describe_image(self, image: Image.Image, description_prompt: str) -> str:
        """Return mock description."""
        return self.mock_description
    
    def describe_with_context(
        self,
        page_image: Image.Image,
        coords: List[int],
        description_prompt: str = None
    ) -> str:
        """Context-aware description mock - returns mock_description."""
        return self.mock_description
    
    def filter_images(
        self,
        image_refs: List[ImageRef],
        source_image: Image.Image
    ) -> Tuple[List[int], List[ImageRef]]:
        """Keep or filter all based on settings."""
        image_only = [r for r in image_refs if r.label == "image"]
        if self.keep_all:
            return list(range(len(image_only))), image_only
        else:
            return [], []

