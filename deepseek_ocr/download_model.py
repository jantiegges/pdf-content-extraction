#!/usr/bin/env python
"""
Download DeepSeek-OCR model to local cache for offline use.

This script downloads all required model files from HuggingFace
to the local ./models directory, enabling offline operation.

Usage:
    python download_model.py
"""

import os
import sys
from pathlib import Path


def main():
    """Download model to local cache."""
    print("=" * 60)
    print("DeepSeek-OCR Model Download Script")
    print("=" * 60)
    
    # Set up cache directory
    cache_dir = Path("./models/v2").resolve()
    cache_dir.mkdir(exist_ok=True)
    
    # Set HuggingFace cache environment variables
    os.environ['HF_HOME'] = str(cache_dir)
    os.environ['HUGGINGFACE_HUB_CACHE'] = str(cache_dir)
    
    print(f"\nCache directory: {cache_dir}")
    
    try:
        from huggingface_hub import snapshot_download
    except ImportError:
        print("\nError: huggingface_hub not installed.")
        print("Install with: pip install huggingface_hub")
        return 1
    
    model_id = "deepseek-ai/DeepSeek-OCR-2"
    
    print(f"\nDownloading {model_id}...")
    print("This may take a while for the first download (~6.7GB).\n")
    
    try:
        # Download the full model including all config files
        local_path = snapshot_download(
            repo_id=model_id,
            local_dir=cache_dir,
            local_dir_use_symlinks=False,
            local_files_only=False,
            #resume_download=True,
        )
        
        print(f"\n✓ Model downloaded successfully!")
        print(f"  Location: {local_path}")
        
        # Verify required files exist
        required_files = ["config.json", "model.safetensors.index.json"]
        missing = []
        for f in required_files:
            if not (Path(local_path) / f).exists():
                missing.append(f)
        
        if missing:
            print(f"\n⚠ Warning: Missing files: {missing}")
        else:
            print("\n✓ All required files present!")
            print("\nYou can now run the application offline:")
            print("  python run.py --config configs/ace_base_refine.yaml --input input")
        
        return 0
        
    except Exception as e:
        print(f"\n✗ Download failed: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
