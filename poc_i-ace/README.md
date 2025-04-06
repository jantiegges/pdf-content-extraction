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
```
poetry install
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