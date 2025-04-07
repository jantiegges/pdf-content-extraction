#!/bin/bash
python src/application.py \
    --input-path "/home/dny/ws/pdf-content-extraction/poc_i-ace/input" \
    --output-path "/home/dny/ws/pdf-content-extraction/poc_i-ace/output" \
    --layoutdet-model "/home/dny/ws/pdf-content-extraction/poc_i-ace/models/doclayout_yolo_doctstructbench_imgsz1024.pt" \
    --layoutdet-imgsz 1024 \
    --layoutdet-save_frmt .png \
    --layoutdet-batchsize 8 \
    --layoutdet-confidence 0.55 \
    --layoutdet_classfilter 3 \
    --layoutdet-enumerationtags True
    #--layoutdet-line-width 6 \
    #--layoutdet-font-size 60 \
    #--layoutdet-savefld_ext doclayout-yolo \
    #--pdfconversion-skip True
    #--pdfconversion-uuids True \
    #--layoutdet-skip True \
    #--pdfconversion-dpi 200 \
    #--pdfconversion-workers 2 \
    #--pdfconversion-threads 2 \
    #--layoutdet-device None \
    #--layoutdet-skip False
