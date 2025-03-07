# 🚀 End-to-end content extraction by vision-language models

## 🛠 Prerequisites
- **Python** >= 3.10
---

## 📂 Project Structure
```
e2e_extraction/
│── input/                       # Input files as .jpg
│── models/             	 # ML model folder
│── scripts/                     # Appication API
│── src/             		 # Core logic (python)
│── README.md             	 # ~
```

---

## 🔧 Installation & Deployment
```
pip install vllm pandas openpyxl timm
```
---

## 📥 Download models

use 
```
scripts/download_model.sh 
```

## 🚀 Run evaluation

use 
```
scripts/run_evaluation.sh
```
run `src/merge_xlsx.py` to merge all model-specific .xlsx files into one after a finished evaluation run.

## Evaluation Results

Results of the evaluation are stored together with the input images in the `input` folder.
The `.xlsx` files contain all generated texts of the corresponding model(s) for all inputs - the `markdowns_*` folders contain the generated texts for the respective input image.

Model selection based on:
https://huggingface.co/spaces/opencompass/MMBench

So far evaluated models are:

- 7B: qwen2_vl
https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct

- 7B: llava-onevision
https://huggingface.co/llava-hf/llava-onevision-qwen2-7b-ov-hf

- 8B: InternVL2_5
https://huggingface.co/OpenGVLab/InternVL2_5-8B
 
- 16B: deepseek_vl_v2
https://huggingface.co/deepseek-ai/deepseek-vl2-small

- 38B: InternVL2_5
https://huggingface.co/OpenGVLab/InternVL2_5-38B

- 72B: qwen2_5_vl
https://huggingface.co/Qwen/Qwen2.5-VL-72B-Instruct

- 72B: llava-onevision
https://huggingface.co/llava-hf/llava-onevision-qwen2-72b-ov-hf
