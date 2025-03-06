#!/bin/bash
python ../src/aux.py \
--model-type "qwen2_vl_7B" \
--input-path "../input" \
--max-tokens 2048 \
--prompt "Please extract the content of this slide in Markdown. Use Latex to display formulas and for images & figures, add a short description in the following format [image:<image_description>]"

python ../src/aux.py \
--model-type "llava-onevision_8B" \
--input-path "../input" \
--max-tokens 2048 \
--prompt "Please extract the content of this slide in Markdown. Use Latex to display formulas and for images & figures, add a short description in the following format [image:<image_description>]"

# python ../src/aux.py \
# --model-type "deepseek_vl_v2_16B" \
# --input-path "../input" \
# --max-tokens 2048 \
# --prompt "Please extract the content of this slide in Markdown. Use Latex to display formulas and for images & figures, add a short description in the following format [image:<image_description>]"

# python ../src/aux.py \
# --model-type "InternVL2_5_38B" \
# --input-path "../input" \
# --max-tokens 2048 \
# --prompt "Please extract the content of this slide in Markdown. Use Latex to display formulas and for images & figures, add a short description in the following format [image:<image_description>]"

# python ../src/aux.py \
# --model-type "qwen2_5_vl_72B" \
# --input-path "../input" \
# --max-tokens 2048 \
# --prompt "Please extract the content of this slide in Markdown. Use Latex to display formulas and for images & figures, add a short description in the following format [image:<image_description>]"

# python ../src/aux.py \
# --model-type "llava-onevision72_72B" \
# --input-path "../input" \
# --max-tokens 2048 \
# --prompt "Please extract the content of this slide in Markdown. Use Latex to display formulas and for images & figures, add a short description in the following format [image:<image_description>]"