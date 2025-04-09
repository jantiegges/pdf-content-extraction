#!/bin/bash
python src/application.py \
    --input-path "/home/dny/ws/pdf-content-extraction/poc_i-ace/input" \
    --output-path "/home/dny/ws/pdf-content-extraction/poc_i-ace/output" \
    --layoutdet-model "/home/dny/ws/pdf-content-extraction/poc_i-ace/models/doclayout_yolo_doctstructbench_imgsz1024.pt" \
    --layoutdet-font-path "/usr/share/fonts/truetype/ubuntu/Ubuntu-R.ttf" \
    --layoutdet-imgsz 1024 \
    --layoutdet-savefrmt .png \
    --layoutdet-batchsize 8 \
    --layoutdet-confidence 0.2 \
    --layoutdet_classfilter 3 \
    --layoutdet-enumerationtags True \
    --layoutdet-line-width 12 \
    --layoutdet-font-size 30 \
    --pdfconversion-skip True \
    --layoutdet-skip True \
    --vlocr-model qwen_vl2_5_38B \
    --vlocr-batchsize 1 \
    --max-tokens 4096 \
    --prompt "Please extract the content of this slide in correct Markdown format. Use Latex to display formulas and for images & figures, add a short description in the following format [image-X:<image_description>]. Only describe images & figures that have been marked with a blue bounding-box and assign them the number which is displayed on the left top corner of the corresponding bounding-box as X in the previously mentioned formate, for example [image-1:<image_description>] if the number of that bounding-box is 1. Do not mention any page numbers, sources or information about the lecture series. Now directly start with the markdown output without any further comment:" \
    --pdfconversion-uuids True
    #--pdfconversion-dpi 200 \
