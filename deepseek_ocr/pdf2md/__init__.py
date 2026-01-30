# pdf2md - PDF to Markdown Converter
"""
Modular PDF to Markdown converter using DeepSeek-OCR.

Modules:
    - config: Configuration loading and validation
    - pdf_processor: PDF to image conversion
    - ocr_engine: DeepSeek-OCR wrapper
    - markdown_formatter: Output formatting and parsing
    - image_filter: Relevance filtering for refinement mode
    - visualization: Bounding box drawing
    - pipeline: Main orchestration
"""

__version__ = "0.1.0"
