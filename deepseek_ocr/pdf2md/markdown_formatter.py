# Markdown formatting module
"""
Parse OCR output and format clean markdown with image references.
"""

import re
from dataclasses import dataclass
from typing import List, Tuple


@dataclass
class ImageRef:
    """
    Represents an extracted image reference from OCR output.
    
    Attributes:
        label: Label type (e.g., "image", "title", "table").
        coords: List of bounding box coordinates [[x1,y1,x2,y2], ...].
        raw_match: Original matched string from OCR output.
    """
    label: str
    coords: List[List[int]]
    raw_match: str


class MarkdownFormatter:
    """
    Format OCR output into clean markdown with proper image references.
    """
    
    # Pattern to match image/element references in OCR output
    # Format: <|ref|>label<|/ref|><|det|>[[x1,y1,x2,y2],...]<|/det|>
    REF_PATTERN = re.compile(
        r'(<\|ref\|>(.*?)<\|/ref\|><\|det\|>(.*?)<\|/det\|>)',
        re.DOTALL
    )
    
    # Pattern to match markdown image syntax: ![alt](images/page_XXX_img_Y.jpg)
    MD_IMAGE_PATTERN = re.compile(
        r'!\[([^\]]*)\]\((images/page_(\d+)_img_(\d+)\.jpg)\)'
    )
    
    def __init__(self, image_dir: str = "images"):
        """
        Initialize formatter.
        
        Args:
            image_dir: Relative directory name for image references in markdown.
        """
        self.image_dir = image_dir
    
    def format(
        self,
        raw_output: str,
        page_num: int,
        kept_image_indices: List[int] = None
    ) -> Tuple[str, List[ImageRef]]:
        """
        Format raw OCR output into clean markdown.
        
        Args:
            raw_output: Raw text output from OCR model.
            page_num: Page number for generating image filenames.
            kept_image_indices: If provided, only include these image indices.
                               If None, include all images.
        
        Returns:
            Tuple of (formatted_markdown, list_of_image_refs).
        """
        # Extract all references
        all_refs = self.extract_image_refs(raw_output)
        
        # Separate image refs from other refs
        image_refs = [ref for ref in all_refs if ref.label == "image"]
        other_refs = [ref for ref in all_refs if ref.label != "image"]
        
        # Start with raw output
        formatted = raw_output
        
        # Replace image references with markdown image syntax
        img_idx = 0
        for ref in image_refs:
            if kept_image_indices is None or img_idx in kept_image_indices:
                img_filename = f"page_{page_num:03d}_img_{img_idx}.jpg"
                markdown_img = f"![]({self.image_dir}/{img_filename})\n"
                formatted = formatted.replace(ref.raw_match, markdown_img, 1)
            else:
                # Remove filtered images
                formatted = formatted.replace(ref.raw_match, "", 1)
            img_idx += 1
        
        # # Remove non-image reference markers (titles, tables, etc.)
        # for ref in other_refs:
        #     formatted = formatted.replace(ref.raw_match, "", 1)
        
        # # Clean up formatting
        # formatted = self._clean_text(formatted)
        
        return formatted, image_refs
    
    def extract_image_refs(self, text: str) -> List[ImageRef]:
        """
        Extract all image/element references from OCR output.
        
        Args:
            text: Raw OCR output text.
            
        Returns:
            List of ImageRef objects.
        """
        refs = []
        matches = self.REF_PATTERN.findall(text)
        
        for match in matches:
            full_match, label, coords_str = match
            
            # Parse coordinates
            try:
                coords = eval(coords_str)  # List of [x1,y1,x2,y2]
                if not isinstance(coords, list):
                    coords = [coords]
            except (SyntaxError, ValueError):
                coords = []
            
            refs.append(ImageRef(
                label=label.strip(),
                coords=coords,
                raw_match=full_match
            ))
        
        return refs
    
    def _clean_text(self, text: str) -> str:
        """
        Clean up formatting issues in markdown text.
        
        Args:
            text: Text to clean.
            
        Returns:
            Cleaned text.
        """
        # Fix common LaTeX escaping issues
        text = text.replace('\\coloneqq', ':=')
        text = text.replace('\\eqqcolon', '=:')
        
        # Remove excessive newlines
        text = re.sub(r'\n{4,}', '\n\n', text)
        text = re.sub(r'\n{3}', '\n\n', text)
        
        # Strip trailing whitespace from lines
        lines = [line.rstrip() for line in text.split('\n')]
        text = '\n'.join(lines)
        
        # Ensure single trailing newline
        text = text.strip() + '\n'
        
        return text
    
    def get_image_refs_only(self, text: str) -> List[ImageRef]:
        """
        Extract only image references (not titles, tables, etc.).
        
        Args:
            text: Raw OCR output text.
            
        Returns:
            List of ImageRef objects with label == "image".
        """
        all_refs = self.extract_image_refs(text)
        return [ref for ref in all_refs if ref.label == "image"]
    
    def detect_markdown_images(self, text: str) -> List[Tuple[str, str, int, int]]:
        """
        Detect markdown image references in text.
        
        Args:
            text: Markdown text to search.
            
        Returns:
            List of (full_match, alt_text, page_num, img_num) tuples.
        """
        results = []
        for match in self.MD_IMAGE_PATTERN.finditer(text):
            alt_text = match.group(1)
            page_num = int(match.group(3))
            img_num = int(match.group(4))
            results.append((match.group(0), alt_text, page_num, img_num))
        return results
    
    def update_image_description(
        self,
        text: str,
        page_num: int,
        img_num: int,
        description: str
    ) -> str:
        """
        Update the alt text for a specific image reference.
        
        Transforms: ![](images/page_001_img_0.jpg)
        To:         ![description](images/page_001_img_0.jpg)
        
        Args:
            text: Markdown text containing image references.
            page_num: Page number of the image to update.
            img_num: Image number on that page.
            description: New description to insert as alt text.
            
        Returns:
            Updated markdown text with description inserted.
        """
        # Clean up description - remove special tokens and extra whitespace
        description = description.replace('<｜end▁of▁sentence｜>', '')
        description = description.strip()
        # Replace newlines with spaces for alt text
        description = ' '.join(description.split())
        
        # Build the pattern for this specific image
        old_pattern = f"![](images/page_{page_num:03d}_img_{img_num}.jpg)"
        new_pattern = f"![{description}](images/page_{page_num:03d}_img_{img_num}.jpg)"
        
        return text.replace(old_pattern, new_pattern, 1)

