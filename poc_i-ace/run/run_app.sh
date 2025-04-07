#!/bin/bash
python src/application.py \
    --input-path "/home/dny/ws/pdf-content-extraction/poc_i-ace/input" \
    --output-path "/home/dny/ws/pdf-content-extraction/poc_i-ace/output" \
    --layoutdet-model "/home/dny/ws/pdf-content-extraction/poc_i-ace/models/doclayout_yolo_doctstructbench_imgsz1024.pt" \
    --layoutdet-font-path "/usr/share/fonts/truetype/ubuntu/Ubuntu-R.ttf" \
    --layoutdet-imgsz 1024 \
    --layoutdet-save_frmt .png \
    --layoutdet-batchsize 8 \
    --layoutdet-confidence 0.2 \
    --layoutdet_classfilter 3 \
    --layoutdet-enumerationtags True \
    --layoutdet-line-width 12 \
    --layoutdet-font-size 12
    #--pdfconversion-skip True
    #--layoutdet-savefld_ext doclayout-yolo \
    #--pdfconversion-uuids True \
    #--layoutdet-skip True \
    #--pdfconversion-dpi 200 \
    #--pdfconversion-workers 2 \
    #--pdfconversion-threads 2 \
    #--layoutdet-device None \
    #--layoutdet-skip False
