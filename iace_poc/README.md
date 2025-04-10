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

## 🚀 Run evaluation
 
```
sh run/run_app.sh
```

## 📊 Results

The folder `input_processed` contains final markdown outputs, layout detection results and save image crops for the test documents, with DocLayout-YOLO as layout detector and several VL models for extraction prompting:

- InternVL 2.5 78B
- InternVL 2.5 38B
- QwenVL 2.5 72B
- QwenVL 2.5 38B
- Ovis2 34B (tbd)