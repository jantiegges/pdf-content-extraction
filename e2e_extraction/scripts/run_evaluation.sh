#!/bin/bash
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
PARENT_DIR="$(dirname "$SCRIPT_DIR")"

# python "$PARENT_DIR/src/evaluate_e2e.py" \
# --model-type "qwen2_vl_7B" \
# --input-path "../input" \
# --max-tokens 2048 \
# --prompt "Please extract the content of this slide in Markdown. Use Latex to display formulas and for images & figures, add a short description in the following format [image:<image_description>]"

# python "$PARENT_DIR/src/evaluate_e2e.py" \
# --model-type "llava-onevision_8B" \
# --input-path "../input" \
# --max-tokens 2048 \
# --prompt "Please extract the content of this slide in Markdown. Use Latex to display formulas and for images & figures, add a short description in the following format [image:<image_description>]"

# python "$PARENT_DIR/src/evaluate_e2e.py" \
# --model-type "deepseek_vl_v2_16B" \
# --input-path "../input" \
# --max-tokens 2048 \
# --prompt "Please extract the content of this slide in Markdown. Use Latex to display formulas and for images & figures, add a short description in the following format [image:<image_description>]"

# python "$PARENT_DIR/src/evaluate_e2e.py" \
# --model-type "InternVL2_5_38B" \
# --input-path "../input" \
# --max-tokens 2048 \
# --prompt "Please extract the content of this slide in Markdown. Use Latex to display formulas and for images & figures, add a short description in the following format [image:<image_description>]"

# python "$PARENT_DIR/src/evaluate_e2e.py" \
# --model-type "qwen2_5_vl_72B" \
# --input-path "../input" \
# --max-tokens 2048 \
# --prompt "Please extract the content of this slide in Markdown. Use Latex to display formulas and for images & figures, add a short description in the following format [image:<image_description>]"

# python "$PARENT_DIR/src/evaluate_e2e.py" \
# --model-type "llava-onevision72_72B" \
# --input-path "../input" \
# --max-tokens 2048 \
# --prompt "Please extract the content of this slide in Markdown. Use Latex to display formulas and for images & figures, add a short description in the following format [image:<image_description>]"

# python "$PARENT_DIR/src/evaluate_e2e.py" \
# --model-type "InternVL2_5_8B" \
# --input-path "../input" \
# --max-tokens 2048 \
# --prompt "Please extract the content of this slide in Markdown. Use Latex to display formulas and for images & figures, add a short description in the following format [image:<image_description>]"

# python "$PARENT_DIR/src/evaluate_docling.py" \
# --input-path "../input/attention" \

# python "$PARENT_DIR/src/evaluate_docling.py" \
# --input-path "../input/ecommerce" \

# python "$PARENT_DIR/src/evaluate_docling.py" \
# --input-path "../input/emotion" \

# python "$PARENT_DIR/src/evaluate_docling.py" \
# --input-path "../input/harvardecon" \

# python "$PARENT_DIR/src/evaluate_docling.py" \
# --input-path "../input/linearealgebra" \

# python "$PARENT_DIR/src/evaluate_docling.py" \
# --input-path "../input/rechnungslegung" \