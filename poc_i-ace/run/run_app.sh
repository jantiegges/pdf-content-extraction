#!/bin/bash
python src/application.py \
    --input-path "/home/dny/ws/pdf-content-extraction/poc_i-ace/input" \
    --output-path "/home/dny/ws/pdf-content-extraction/poc_i-ace/output" \
    --layoutdet-savefld_ext doclayout-yolo \
    --layoutdet-save_frmt .png \
    --layoutdet-line-width 14 \
    --layoutdet-confidence 0.7
    #--pdfconversion-skip True
    #--pdfconversion-uuids True \
    #--layoutdet-skip True \
    #--pdfconversion-dpi 200 \
    #--pdfconversion-workers 2 \
    #--pdfconversion-threads 2 \
    #--layoutdet-model /home/dny/ws/pdf-content-extraction/poc_i-ace/models/doclayout_yolo_doctstructbench_imgsz1024.pt \
    #--layoutdet-imgsz 1024 \
    #--layoutdet-font-size 20 \
    #--layoutdet-batchsize None \
    #--layoutdet-device None \
    #--layoutdet-skip False
