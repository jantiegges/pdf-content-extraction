#!/bin/bash

export YOLO_VERBOSE=False

streamlit run gui.py -- \
--model "/home/dny/ws/docsynth/westai_src/models/doclayout_yolo_doctstructbench_imgsz1024.pt" \
--conf 0.2 \
--device "cuda" \
--imgsz 1024 \
--line-width 5 \
--font-size 20 \
--pdf-path "/home/dny/ws/docsynth/westai_src/input/2306.12241v7.pdf" \
--res-path "/home/dny/ws/docsynth/westai_src/output" \
--tmp-path "/home/dny/ws/docsynth/westai_src/tmp"