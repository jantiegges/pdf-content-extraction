# Visualization module
"""
Bounding box visualization for extracted images.
"""

from typing import List, Tuple

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from .markdown_formatter import ImageRef


class BoundingBoxVisualizer:
    """
    Draw bounding boxes on images to visualize extracted regions.
    
    Creates transparent overlays showing figure/image locations.
    """
    
    # Coordinate normalization factor (OCR uses 0-999 scale)
    COORD_SCALE = 999
    
    def __init__(self, alpha: float = 0.3, line_width: int = 2):
        """
        Initialize visualizer.
        
        Args:
            alpha: Transparency for box fill (0.0-1.0).
            line_width: Width of bounding box outlines.
        """
        self.alpha = alpha
        self.line_width = line_width
        self._font = ImageFont.load_default()
    
    def draw_boxes(
        self,
        image: Image.Image,
        image_refs: List[ImageRef],
        colors: List[Tuple[int, int, int]] = None
    ) -> Image.Image:
        """
        Draw bounding boxes on an image.
        
        Args:
            image: Source PIL Image to draw on.
            image_refs: List of ImageRef objects with coordinates.
            colors: Optional list of RGB colors for each ref.
                   If None, random colors are generated.
        
        Returns:
            New PIL Image with bounding boxes drawn.
        """
        # Work on a copy
        result = image.copy()
        if result.mode != 'RGB':
            result = result.convert('RGB')
        
        draw = ImageDraw.Draw(result)
        
        # Create transparent overlay for fills
        overlay = Image.new('RGBA', result.size, (0, 0, 0, 0))
        overlay_draw = ImageDraw.Draw(overlay)
        
        img_width, img_height = image.size
        
        for idx, ref in enumerate(image_refs):
            # Get or generate color
            if colors and idx < len(colors):
                color = colors[idx]
            else:
                np.random.seed(idx)
                color = (
                    np.random.randint(50, 200),
                    np.random.randint(50, 200),
                    np.random.randint(50, 255)
                )
            
            # Semi-transparent fill color
            fill_color = color + (int(255 * self.alpha),)
            
            for coords in ref.coords:
                if len(coords) != 4:
                    continue
                
                # Normalize coordinates from 0-999 scale to actual image size
                x1, y1, x2, y2 = self._normalize_coords(
                    coords, (img_width, img_height)
                )
                
                # Draw filled rectangle on overlay
                overlay_draw.rectangle(
                    [x1, y1, x2, y2],
                    fill=fill_color,
                    outline=None
                )
                
                # Draw outline on main image
                draw.rectangle(
                    [x1, y1, x2, y2],
                    outline=color,
                    width=self.line_width
                )
                
                # Draw label
                self._draw_label(draw, ref.label, x1, y1, color)
        
        # Composite overlay onto result
        result = Image.alpha_composite(result.convert('RGBA'), overlay)
        return result.convert('RGB')
    
    def _normalize_coords(
        self,
        coords: List[int],
        img_size: Tuple[int, int]
    ) -> Tuple[int, int, int, int]:
        """
        Convert 0-999 normalized coordinates to actual pixel coordinates.
        
        Args:
            coords: [x1, y1, x2, y2] in 0-999 scale.
            img_size: (width, height) of target image.
            
        Returns:
            (x1, y1, x2, y2) in pixel coordinates.
        """
        x1, y1, x2, y2 = coords
        width, height = img_size
        
        return (
            int(x1 / self.COORD_SCALE * width),
            int(y1 / self.COORD_SCALE * height),
            int(x2 / self.COORD_SCALE * width),
            int(y2 / self.COORD_SCALE * height),
        )
    
    def _draw_label(
        self,
        draw: ImageDraw.Draw,
        label: str,
        x: int,
        y: int,
        color: Tuple[int, int, int]
    ) -> None:
        """Draw a label above the bounding box."""
        # Position label above box
        text_y = max(0, y - 15)
        
        # Get text size
        bbox = draw.textbbox((0, 0), label, font=self._font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        # Draw background for label
        draw.rectangle(
            [x, text_y, x + text_width + 4, text_y + text_height + 2],
            fill=(255, 255, 255)
        )
        
        # Draw label text
        draw.text((x + 2, text_y), label, font=self._font, fill=color)
    
    def crop_region(
        self,
        image: Image.Image,
        coords: List[int]
    ) -> Image.Image:
        """
        Crop a region from an image based on normalized coordinates.
        
        Args:
            image: Source PIL Image.
            coords: [x1, y1, x2, y2] in 0-999 scale.
            
        Returns:
            Cropped PIL Image.
        """
        x1, y1, x2, y2 = self._normalize_coords(coords, image.size)
        return image.crop((x1, y1, x2, y2))
    
    def highlight_region(
        self,
        image: Image.Image,
        coords: List[int],
        color: Tuple[int, int, int] = (255, 0, 0),
        width: int = 5
    ) -> Image.Image:
        """
        Create a copy of the image with a highlighted border around a region.
        
        Used for visual context mode to mark the region being analyzed.
        
        Args:
            image: Source PIL Image.
            coords: [x1, y1, x2, y2] in 0-999 scale.
            color: RGB color tuple for the highlight border.
            width: Width of the border in pixels.
            
        Returns:
            New PIL Image with highlighted region.
        """
        # Work on a copy
        result = image.copy()
        if result.mode != 'RGB':
            result = result.convert('RGB')
        
        draw = ImageDraw.Draw(result)
        
        # Normalize coordinates to pixel values
        x1, y1, x2, y2 = self._normalize_coords(coords, image.size)
        
        # Draw a thick border rectangle around the region
        for i in range(width):
            draw.rectangle(
                [x1 - i, y1 - i, x2 + i, y2 + i],
                outline=color,
                width=1
            )
        
        return result

