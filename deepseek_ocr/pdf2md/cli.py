# Command-line interface module
"""
CLI for PDF to Markdown converter.
"""

import argparse
import logging
import sys
from pathlib import Path

from .config import Config, load_config
from .pipeline import ConversionPipeline


def setup_logging(verbose: bool = False) -> None:
    """Configure logging."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%H:%M:%S"
    )


def parse_args() -> argparse.Namespace:
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        prog="pdf2md",
        description="Convert PDF documents to Markdown using DeepSeek-OCR"
    )
    
    parser.add_argument(
        "--config", "-c",
        type=Path,
        help="Path to YAML configuration file"
    )
    
    parser.add_argument(
        "--input", "-i",
        type=Path,
        help="Input directory containing PDF files"
    )
    
    parser.add_argument(
        "--output", "-o",
        type=Path,
        help="Output directory for markdown files"
    )
    
    parser.add_argument(
        "--mode", "-m",
        choices=["normal", "refinement"],
        help="Processing mode"
    )
    
    parser.add_argument(
        "--model-size",
        choices=["tiny", "small", "base", "large", "gundam"],
        help="Model size to use"
    )
    
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Enable verbose logging"
    )
    
    return parser.parse_args()


def main() -> int:
    """Main entry point."""
    args = parse_args()
    setup_logging(args.verbose)
    
    logger = logging.getLogger(__name__)
    
    # Load configuration
    if args.config:
        logger.info(f"Loading config from: {args.config}")
        config = load_config(args.config)
    else:
        # Try default config path
        default_config = Path("configs/default.yaml")
        if default_config.exists():
            config = load_config(default_config)
        else:
            config = Config()
    
    # Apply CLI overrides
    if args.input:
        config.paths.input = str(args.input)
    if args.output:
        config.paths.output = str(args.output)
    if args.mode:
        config.mode = args.mode
    if args.model_size:
        config.model.size = args.model_size
    
    # Validate paths
    input_path = Path(config.paths.input)
    output_path = Path(config.paths.output)
    
    if not input_path.exists():
        logger.error(f"Input path does not exist: {input_path}")
        return 1
    
    # Log configuration
    logger.info(f"Mode: {config.mode}")
    logger.info(f"Model: {config.model.name} ({config.model.size})")
    logger.info(f"Input: {input_path}")
    logger.info(f"Output: {output_path}")
    
    # Create and run pipeline
    try:
        pipeline = ConversionPipeline(config)
        pipeline.run(input_path, output_path)
        logger.info("Conversion complete!")
        return 0
    except Exception as e:
        logger.error(f"Conversion failed: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
