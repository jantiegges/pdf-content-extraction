# PDF to Markdown Converter (pdf2md)

Convert PDF documents to Markdown format using DeepSeek-OCR with configurable models and processing modes.

## Quick Start

```bash
# Activate conda environment
conda activate deepseek-ocr

# Basic usage with default config
python run.py --input input/attention --output output/attention

# Use specific config
python run.py --config configs/tiny_fast.yaml --input input/attention

# Refinement mode (filters out logos/icons)
python run.py --mode refinement --input input/attention
```

## Installation

1. **Clone and setup environment:**
```bash
conda create -n deepseek-ocr python=3.12.9 -y
conda activate deepseek-ocr
pip install torch==2.6.0 torchvision==0.21.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cu118
pip install -r requirements.txt
```

2. **First run** will download the model (~7GB) to `models/` folder.

## Configuration

YAML config files in `configs/`:

| Config | Model Size | Use Case |
|--------|------------|----------|
| `default.yaml` | small (640×640) | Balanced quality/speed |
| `tiny_fast.yaml` | tiny (512×512) | Quick testing |
| `large_quality.yaml` | large (1280×1280) | Best quality |

### Key Settings

```yaml
model:
  size: "tiny"  # tiny|small|base|large|gundam
  cache_dir: "./models"

mode: "normal"  # normal | refinement

prompts:
  ocr: "<image>\n<|grounding|>Convert the document to markdown..."
```

## Run Modes

### Normal Mode
Converts each PDF page to markdown, extracting all detected images with bounding boxes.

### Refinement Mode
Two-pass processing:
1. Extract markdown + all images
2. Re-analyze each image to filter out logos, icons, and decorative elements

## Output Structure

```
output/
├── subfolder_name/
│   ├── page_001.md
│   ├── page_002.md
│   └── images/
│       ├── page_001_img_0.jpg  # With bounding box overlay
│       └── page_002_img_0.jpg
```

## CLI Options

| Option | Description |
|--------|-------------|
| `--config` | Path to YAML config file |
| `--input` | Input directory path |
| `--output` | Output directory path |
| `--mode` | Processing mode: normal / refinement |
| `--model-size` | Override model: tiny/small/base/large/gundam |
