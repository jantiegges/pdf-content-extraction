# 🧿 i-ace: image-aware content extractor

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
install DocLayout-YOLO:
```
git clone https://github.com/opendatalab/DocLayout-YOLO.git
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
scripts/process_inputs.sh
```