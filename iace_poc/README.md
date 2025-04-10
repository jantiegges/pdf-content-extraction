# 🧿 IACE: Image-Aware Content Extractor

## 🛠 Prerequisites
- **Python** >= 3.10
- **Poetry** (install instructions: https://python-poetry.org/docs/)
- **Poppler** (sudo apt install poppler-utils)
- **git lfs** (sudo apt install git-lfs)
---

## 📂 Project Structure
```
iace /
│── input/
│── models/
│── run/
│── src/
│── README.md
└── pyproject.toml
```

---

## 🔧 Installation & Deployment
install i-ace:
```
poetry install
```
install DocLayout-YOLO (modified from https://github.com/opendatalab/DocLayout-YOLO.git):
```
cd DocLayout-YOLO
python -m pip install -e .
```
---

## 📥 Download models
 
```
sh run/download_models.sh 
```
Note: Ovis2 models require `pip install flash-attn`, which requires an available CUDA installation

## 🚀 Run evaluation
 
```
sh run/run_app.sh
```

## 🧾 Argument Overview

| Argument Name                        | Required | Type     | Default      | Help Text |
|-------------------------------------|----------|----------|--------------|-----------|
| `--input-path`                      | ✅        | `str`    | –            | Path to input PDF files |
| `--output-path`                     | ✅        | `str`    | –            | Path for extraction results |
| `--pdfconversion-dpi`              | ❌        | `int`    | `200`        | PDF conversion quality in dpi |
| `--pdfconversion-workers`          | ❌        | `int`    | `None`       | Num workers for pdf conversion. Defaults to as needed |
| `--pdfconversion-threads`          | ❌        | `int`    | `2`          | Num threads for single PDF conversion. Defaults to 2 |
| `--pdfconversion-uuids`            | ❌        | `bool`   | `False`      | Generate output folders with uuids |
| `--pdfconversion-skip`             | ❌        | `bool`   | `False`      | Skip PDF conversion step |
| `--layoutdet-savefld-ext`          | ❌        | `str`    | `"layout-detection"` | Folder name to save layout detection results |
| `--layoutdet-savefrmt`             | ❌        | `str`    | `.jpg`       | Image format for saving layout detection results |
| `--layoutdet-model`                | ✅        | `str`    | `None`       | Path to layout detection model |
| `--layoutdet-imgsz`                | ❌        | `int`    | `1024`       | DocLayout-YOLO image size parameter |
| `--layoutdet-line-width`           | ❌        | `int`    | `6`          | Bounding box line width |
| `--layoutdet-boxcolor`             | ❌        | `int+`   | `(255, 0, 0)` | Bounding box frame color |
| `--layoutdet-txtcolor`             | ❌        | `int+`   | `(255, 255, 255)` | Bounding box label color |
| `--layoutdet-font-path`            | ❌        | `str`    | `Arial.tff`  | Path to font for layout detection result |
| `--layoutdet-font-size`            | ❌        | `int`    | `30`         | Font size for bounding box labels |
| `--layoutdet-labelpos`             | ❌        | `str`    | `"inside"`   | Position the label annotation 'inside', 'outside' or 'dynamic'. Defaults to inside |
| `--layoutdet-confidence`           | ❌        | `float`  | `0.2`        | Omit detection below confidence. Defaults to 0.2 |
| `--layoutdet-classfilter`          | ❌        | `int+`   | `[3]`        | Class ids to plot in results as bounding boxes |
| `--layoutdet-enumerationtags`      | ❌        | `bool`   | `False`      | Label bounding boxes with integer numbers |
| `--layoutdet-batchsize`            | ❌        | `int`    | `None`       | Batch size for layout detection |
| `--layoutdet-device`               | ❌        | `str`    | `None`       | Device for layout detection model |
| `--layoutdet-skip`                 | ❌        | `bool`   | `False`      | Skip layout detection step |
| `--vlocr-savefld-ext`              | ❌        | `str`    | `"vl-ocr"`   | Folder name for vl ocr results |
| `--vlocr-model`                    | ❌        | `str`    | `"qwen_vl2_5_38B"` | Huggingface model name. |
| `--gemini-apikey`                  | ❌        | `str`    | `None`       | Gemini API key, needed if model is gemini |
| `--gemini-timelimit`               | ❌        | `int`    | `61`         | Number of seconds to pause between API calls |
| `--gemini-nlimit`                  | ❌        | `int`    | `15`         | Number of prompts to progress between pauses to API calls |
| `--vlocr_maxworkers`               | ❌        | `int`    | `10`         | Number of threads for preprocessing tasks |
| `--vlocr-batchsize`                | ❌        | `int`    | `1`          | Batch size for VL prompt |
| `--disable-mm-preprocessor-cache`  | ❌        | `bool`   | `False` (flag) | If True, disables caching of multi-modal preprocessor/mapper. |
| `--temperature`                    | ❌        | `float`  | `0.0`        | Creativity of VL model. Defaults to 0.0 |
| `--max-tokens`                     | ❌        | `int`    | `4092`       | Maximum number of response tokens. Defualts to 4092 |
| `--prompt`                         | ❌        | `str`    | `None`       | Prompt for VL OCR |
| `--vlocr-skip`                     | ❌        | `bool`   | `False`      | Skip VL OCR extraction step |
| `--merge-xlsx`                     | ❌        | `bool`   | `False`      | Create a single xlsx files from single result xlsx |
| `--create-markdowns`               | ❌        | `bool`   | `False`      | Create markdown files from VL OCR xlsx output format |
| `--create-markdowns`               | ❌        | `bool`   | `False`      | Process markdown files and create link to cropped images |


## 📊 Results

The folder `input_processed` contains final markdown outputs, layout detection results and save image crops for the test documents, with DocLayout-YOLO as layout detector and several VL models for extraction prompting:

- InternVL 2.5 78B
- InternVL 2.5 38B
- QwenVL 2.5 72B
- QwenVL 2.5 38B
- Ovis2 34B (tbd)