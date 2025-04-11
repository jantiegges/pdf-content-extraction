#!/bin/bash -x

PAR_CONDA_ENV_NAME=iace
PAR_PATH_TO_PROGRAM=run_app_jureca_gpu1.sh

# Source conda environment
source ~/.bashrc
conda activate $PAR_CONDA_ENV_NAME

# IMPORTANT WORKAROUND FOR DC-HWAI PARTITION - not using RDMA, otherwise does not work
export NCCL_NET_GDR_LEVEL=0 # set to 0 for H100

python ../src/application.py \
 --input-path "/p/scratch/westai0039/dny/iace_poc/input" \
 --output-path "/p/scratch/westai0039/dny/iace_poc/output" \
 --layoutdet-model "/p/scratch/westai0039/dny/iace_poc/models/doclayout_yolo_doctstructbench_imgsz1024.pt" \
 --layoutdet-font-path "/usr/share/fonts/truetype/ubuntu/Ubuntu-R.ttf" \
 --layoutdet-imgsz 1024 \
 --layoutdet-savefrmt .png \
 --layoutdet-batchsize 8 \
 --layoutdet-confidence 0.2 \
 --layoutdet_classfilter 3 \
 --layoutdet-enumerationtags True \
 --pdfconversion-skip True \
 --layoutdet-skip True \
 --vlocr-model qwen_vl2_5_72B \
 --vlocr-batchsize 10 \
 --max-tokens 4096 \
 --prompt "Please extract the content of this slide in correct Markdown format. Use Latex to display formulas and for images & figures, add a short description in the following format [image-X:<image_description>]. Only describe images & figures that have been marked with a blue bounding-box and assign them the number which is displayed on the left top corner of the corresponding bounding-box as X in the previously mentioned formate, that means use [image-X:<image_description>] as format if the number of that bounding-box is X. Make sure X matches the number of the bounding-box in the image. In your extraction, do not mention any page numbers, sources or information about the lecture series. Now directly start with the markdown output without any further comment:" \

python ../src/application.py \
 --input-path "/p/scratch/westai0039/dny/iace_poc/input" \
 --output-path "/p/scratch/westai0039/dny/iace_poc/output" \
 --layoutdet-model "/p/scratch/westai0039/dny/iace_poc/models/doclayout_yolo_doctstructbench_imgsz1024.pt" \
 --layoutdet-font-path "/usr/share/fonts/truetype/ubuntu/Ubuntu-R.ttf" \
 --layoutdet-imgsz 1024 \
 --layoutdet-savefrmt .png \
 --layoutdet-batchsize 8 \
 --layoutdet-confidence 0.2 \
 --layoutdet_classfilter 3 \
 --layoutdet-enumerationtags True \
 --pdfconversion-skip True \
 --layoutdet-skip True \
 --vlocr-model InternVL2_5_78B \
 --vlocr-batchsize 10 \
 --max-tokens 4096 \
 --prompt "Please extract the content of this slide in correct Markdown format. Use Latex to display formulas and for images & figures, add a short description in the following format [image-X:<image_description>]. Only describe images & figures that have been marked with a blue bounding-box and assign them the number which is displayed on the left top corner of the corresponding bounding-box as X in the previously mentioned formate, that means use [image-X:<image_description>] as format if the number of that bounding-box is X. Make sure X matches the number of the bounding-box in the image. In your extraction, do not mention any page numbers, sources or information about the lecture series. Now directly start with the markdown output without any further comment:" \
