#!/bin/bash
# python ../src/download_model.py --model-name opendatalab/DocLayout-YOLO \
# --local-model-name doclayout_yolo \
# --save-path ../models

python ../src/download_model.py --model-name OpenGVLab/InternVL2_5-78B-MPO \
--local-model-name InternVL2_5_78B_MPO \
--save-path ../models

python ../src/download_model.py --model-name OpenGVLab/InternVL2_5-38B-MPO \
--local-model-name InternVL2_5_38B_MPO \
--save-path ../models

python ../src/download_model.py --model-name Qwen/Qwen2.5-VL-72B-Instruct \
--local-model-name qwen_vl2_5_72B \
--save-path ../models

python ../src/download_model.py --model-name Qwen/Qwen2.5-VL-32B-Instruct \
--local-model-name qwen_vl2_5_38B \
--save-path ../models

python ../src/download_model.py --model-name AIDC-AI/Ovis2-34B \
--local-model-name ovis2_34B \
--save-path ../models

python ../src/download_model.py --model-name allenai/Molmo-72B-0924 \
--local-model-name Molmo_72B \
--save-path ../models
