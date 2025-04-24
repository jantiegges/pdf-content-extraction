# DINO-DocLayout

## 🛠 Prerequisites
- **Python** >= 3.10
- **Poetry** (install instructions: https://python-poetry.org/docs/)
- **Poppler** (sudo apt install poppler-utils)
- **git lfs** (sudo apt install git-lfs)
---

## 📂 Project Structure
```
tmp /
│── input/
│── models/
│── run/
│── src/
│── README.md
└── pyproject.toml
```

---

## 🔧 Installation & Deployment
TMP
```
poetry install
```
---


## 🚀 Run application
TMP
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


## 📊 Results

TMP