# PDF processing module
"""
Convert PDF documents to PIL Images using PyMuPDF.
"""

import io
from pathlib import Path
from typing import List, Tuple

import fitz  # PyMuPDF
from PIL import Image


class PDFProcessor:
    """
    Handles PDF to image conversion.
    
    Attributes:
        dpi: Resolution for rendering PDF pages (default: 144).
    """
    
    def __init__(self, dpi: int = 144):
        """
        Initialize PDF processor.
        
        Args:
            dpi: Dots per inch for rendering. Higher values = better quality.
        """
        self.dpi = dpi
        self._zoom = dpi / 72.0
    
    def process(self, pdf_path: Path) -> List[Tuple[int, Image.Image]]:
        """
        Convert all pages of a PDF to images.
        
        Args:
            pdf_path: Path to PDF file.
            
        Returns:
            List of (page_number, PIL.Image) tuples. Page numbers are 1-indexed.
            
        Raises:
            FileNotFoundError: If PDF file doesn't exist.
            RuntimeError: If PDF cannot be opened.
        """
        if not pdf_path.exists():
            raise FileNotFoundError(f"PDF not found: {pdf_path}")
        
        images = []
        pdf_document = None
        
        try:
            pdf_document = fitz.open(pdf_path)
            matrix = fitz.Matrix(self._zoom, self._zoom)
            
            for page_num in range(pdf_document.page_count):
                page = pdf_document[page_num]
                pixmap = page.get_pixmap(matrix=matrix, alpha=False)
                
                # Convert to PIL Image
                img_data = pixmap.tobytes("png")
                img = Image.open(io.BytesIO(img_data))
                
                # Store with 1-indexed page number
                images.append((page_num + 1, img.copy()))
                
        finally:
            if pdf_document:
                pdf_document.close()
        
        return images
    
    def get_page_count(self, pdf_path: Path) -> int:
        """
        Get the number of pages in a PDF.
        
        Args:
            pdf_path: Path to PDF file.
            
        Returns:
            Number of pages in the PDF.
        """
        if not pdf_path.exists():
            raise FileNotFoundError(f"PDF not found: {pdf_path}")
        
        pdf_document = None
        try:
            pdf_document = fitz.open(pdf_path)
            return pdf_document.page_count
        finally:
            if pdf_document:
                pdf_document.close()
    
    def process_page(self, pdf_path: Path, page_num: int) -> Image.Image:
        """
        Convert a single page of a PDF to an image.
        
        Args:
            pdf_path: Path to PDF file.
            page_num: Page number (1-indexed).
            
        Returns:
            PIL.Image of the requested page.
            
        Raises:
            ValueError: If page_num is out of range.
        """
        if not pdf_path.exists():
            raise FileNotFoundError(f"PDF not found: {pdf_path}")
        
        pdf_document = None
        try:
            pdf_document = fitz.open(pdf_path)
            
            if page_num < 1 or page_num > pdf_document.page_count:
                raise ValueError(
                    f"Page {page_num} out of range. PDF has {pdf_document.page_count} pages."
                )
            
            page = pdf_document[page_num - 1]  # Convert to 0-indexed
            matrix = fitz.Matrix(self._zoom, self._zoom)
            pixmap = page.get_pixmap(matrix=matrix, alpha=False)
            
            img_data = pixmap.tobytes("png")
            img = Image.open(io.BytesIO(img_data))
            return img.copy()
            
        finally:
            if pdf_document:
                pdf_document.close()
