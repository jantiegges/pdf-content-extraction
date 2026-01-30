# Pipeline module
"""
Main orchestration for PDF to Markdown conversion.
"""

import logging
from pathlib import Path
from typing import List, Optional, Dict
import time
import json

from PIL import Image

from .config import Config
from .pdf_processor import PDFProcessor
from .ocr_engine import OCREngine, MockOCREngine
from .markdown_formatter import MarkdownFormatter, ImageRef
from .visualization import BoundingBoxVisualizer
from .image_filter import ImageRelevanceFilter


logger = logging.getLogger(__name__)


class ConversionPipeline:
    """
    Orchestrates the full PDF to Markdown conversion process.
    
    Supports two modes:
    - normal: Extract markdown + all images with bounding boxes
    - refinement: Two-pass with image relevance filtering
    """
    
    def __init__(self, config: Config, ocr_engine=None):
        """
        Initialize the pipeline.
        
        Args:
            config: Configuration object.
            ocr_engine: Optional pre-initialized OCR engine (for testing).
        """
        self.config = config
        self._pdf_processor = PDFProcessor(dpi=config.processing.dpi)
        self._formatter = MarkdownFormatter()
        self._visualizer = BoundingBoxVisualizer()
        
        # Use provided engine or create new one
        if ocr_engine:
            self._ocr_engine = ocr_engine
        else:
            self._ocr_engine = OCREngine(config.model)
        
        self._image_filter = None
    
    def run(self, input_dir: Path, output_dir: Path) -> None:
        """
        Process all PDFs in input directory.
        
        Args:
            input_dir: Directory containing PDF files (can be nested).
            output_dir: Directory to write output files.
        """
        input_dir = Path(input_dir)
        output_dir = Path(output_dir)
        
        if not input_dir.exists():
            raise FileNotFoundError(f"Input directory not found: {input_dir}")
        
        # Find all PDFs
        pdf_files = list(input_dir.rglob("*.pdf"))
        
        if not pdf_files:
            logger.warning(f"No PDF files found in {input_dir}")
            return
        
        logger.info(f"Found {len(pdf_files)} PDF files to process")
        
        # Initialize OCR engine
        if not self._ocr_engine.is_initialized:
            logger.info("Initializing OCR engine...")
            self._ocr_engine.initialize()
        
        # Initialize image filter for refinement mode
        if self.config.mode == "refinement":
            self._image_filter = ImageRelevanceFilter(
                self._ocr_engine,
                self.config.prompts.image_filter,
                context_strategy=self.config.processing.context_strategy,
                contextual_filter_prompt=self.config.prompts.image_filter_contextual,
                visual_filter_prompt=self.config.prompts.image_filter_visual,
                contextual_description_prompt=self.config.prompts.image_description_contextual,
                visual_description_prompt=self.config.prompts.image_description_visual,
                highlight_color=self.config.processing.highlight_color,
                highlight_width=self.config.processing.highlight_width
            )
        
        # Process each PDF
        for pdf_path in pdf_files:
            # Determine output folder based on parent subfolder name
            relative_parent = pdf_path.parent.relative_to(input_dir)
            output_folder = output_dir / relative_parent
            
            logger.info(f"Processing: {pdf_path.name} -> {output_folder}")
            self.process_pdf(pdf_path, output_folder)
    
    def process_pdf(self, pdf_path: Path, output_folder: Path) -> None:
        """
        Process a single PDF file.
        
        Args:
            pdf_path: Path to PDF file.
            output_folder: Directory to write output files.
        """
        # Create output directories
        output_folder.mkdir(parents=True, exist_ok=True)
        images_folder = output_folder / "images"
        images_folder.mkdir(exist_ok=True)
        
        # Convert PDF pages to images
        logger.info(f"Converting PDF pages to images...")
        page_images = self._pdf_processor.process(pdf_path)
        
        # Process each page
        all_time_stats = []
        for page_num, page_image in page_images:
            all_time_stats.append(self._process_page(
                page_num=page_num,
                page_image=page_image,
                output_folder=output_folder,
                images_folder=images_folder
            ))

        with open(str(output_folder) + "/time_stats.txt", "w") as f:
            json.dump(all_time_stats, f, indent=4)

    
    def _process_page(
        self,
        page_num: int,
        page_image: Image.Image,
        output_folder: Path,
        images_folder: Path
    ) -> Dict:
        """Process a single page."""
        logger.debug(f"Processing page {page_num}")

        time_stats = {}
        time_stats["classify"] = []
        time_stats["description"] = []
        
        # Run OCR
        start_time = time.perf_counter()

        raw_output = self._ocr_engine.process_image(
            page_image,
            self.config.prompts.ocr
        )

        end_time = time.perf_counter()
        duration = end_time - start_time

        time_stats["ocr"] = duration
        
        # Extract all image references
        all_image_refs = self._formatter.get_image_refs_only(raw_output)
        
        # Lazy initialization of image filter for refinement mode
        # This ensures filter is available even when process_pdf is called directly
        if self.config.mode == "refinement" and self._image_filter is None:
            self._image_filter = ImageRelevanceFilter(
                self._ocr_engine,
                self.config.prompts.image_filter,
                context_strategy=self.config.processing.context_strategy,
                contextual_filter_prompt=self.config.prompts.image_filter_contextual,
                visual_filter_prompt=self.config.prompts.image_filter_visual,
                contextual_description_prompt=self.config.prompts.image_description_contextual,
                visual_description_prompt=self.config.prompts.image_description_visual,
                highlight_color=self.config.processing.highlight_color,
                highlight_width=self.config.processing.highlight_width
            )
        
        # In normal mode, keep all images
        # In refinement mode, we handle filtering and descriptions differently
        if self.config.mode == "refinement" and self._image_filter:
            # Format markdown first with all images included
            formatted_md, _ = self._formatter.format(
                raw_output, page_num, list(range(len(all_image_refs)))
            )
            
            # Process each image: classify and describe if relevant
            kept_indices = []
            kept_refs = []
            
            for idx, ref in enumerate(all_image_refs):
                if ref.coords and len(ref.coords) > 0:
                    coords = ref.coords[0]
                    if len(coords) == 4:
                        try:
                            # Classify using full page context
                            start_time = time.perf_counter()

                            is_relevant = self._image_filter.classify_with_context(
                                page_image, coords
                            )

                            end_time = time.perf_counter()
                            duration = end_time - start_time

                            time_stats["classify"].append(duration)
                            
                            if is_relevant:
                                kept_indices.append(idx)
                                kept_refs.append(ref)
                                
                                # Generate description using full page context
                                logger.debug(f"Generating description for page {page_num} image {idx}")

                                start_time = time.perf_counter()

                                description = self._image_filter.describe_with_context(
                                    page_image, coords
                                )

                                end_time = time.perf_counter()
                                duration = end_time - start_time

                                time_stats["description"].append(duration)
                                
                                # Update markdown with description
                                formatted_md = self._formatter.update_image_description(
                                    formatted_md, page_num, idx, description
                                )
                            else:
                                # Remove metadata image from markdown
                                old_pattern = f"![](images/page_{page_num:03d}_img_{idx}.jpg)"
                                formatted_md = formatted_md.replace(old_pattern, "", 1)
                                logger.debug(f"Filtered out metadata image {idx} on page {page_num}")
                        except Exception as e:
                            # On error, keep the image without description
                            logger.warning(f"Error processing image {idx} on page {page_num}: {e}")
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
            
            # Clean up any leftover empty lines from removed images
            formatted_md = self._formatter._clean_text(formatted_md)
        else:
            # Normal mode: keep all images
            kept_indices = list(range(len(all_image_refs)))
            kept_refs = all_image_refs
            
            # Format markdown with all images
            formatted_md, _ = self._formatter.format(
                raw_output, page_num, kept_indices
            )
        
        # Save markdown file
        md_filename = f"page_{page_num:03d}.md"
        md_path = output_folder / md_filename
        md_path.write_text(formatted_md, encoding="utf-8")
        
        # Save extracted images with bounding boxes
        self._save_images_with_boxes(
            page_num=page_num,
            page_image=page_image,
            image_refs=kept_refs,
            images_folder=images_folder
        )

        return time_stats
    
    def _save_images_with_boxes(
        self,
        page_num: int,
        page_image: Image.Image,
        image_refs: List[ImageRef],
        images_folder: Path
    ) -> None:
        """Save extracted images with bounding box overlays."""
        if not image_refs:
            return
        
        # Draw all boxes on the page image
        annotated_image = self._visualizer.draw_boxes(page_image, image_refs)
        
        # Save individual cropped images from the annotated version
        for idx, ref in enumerate(image_refs):
            if ref.coords and len(ref.coords) > 0:
                coords = ref.coords[0]
                if len(coords) == 4:
                    # Crop from original (not annotated) for clean image
                    cropped = self._visualizer.crop_region(page_image, coords)
                    
                    # Save cropped image
                    img_filename = f"page_{page_num:03d}_img_{idx}.jpg"
                    img_path = images_folder / img_filename
                    cropped.save(img_path, "JPEG", quality=95)
        
        # Also save the full page with all boxes drawn
        annotated_filename = f"page_{page_num:03d}_annotated.jpg"
        annotated_path = images_folder / annotated_filename
        annotated_image.save(annotated_path, "JPEG", quality=95)


def create_pipeline(config: Config) -> ConversionPipeline:
    """
    Factory function to create a pipeline with proper dependencies.
    
    Args:
        config: Configuration object.
        
    Returns:
        Initialized ConversionPipeline.
    """
    return ConversionPipeline(config)
