#!/bin/bash
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
PARENT_DIR="$(dirname "$SCRIPT_DIR")"
PROMPT="$asdf"

python "$PARENT_DIR/src/evaluate_e2e.py" \
--model-type "InternVL2_5_78B_MPO" \
--input-path "../input" \
--max-tokens 2048 \
--prompt $PROMPT

python "$PARENT_DIR/src/evaluate_e2e.py" \
--model-type "InternVL2_5_38B_MPO" \
--input-path "../input" \
--max-tokens 2048 \
--prompt $PROMPT

python "$PARENT_DIR/src/evaluate_e2e.py" \
--model-type "qwen_vl2_5_72B" \
--input-path "../input" \
--max-tokens 2048 \
--prompt $PROMPT

python "$PARENT_DIR/src/evaluate_e2e.py" \
--model-type "qwen_vl2_5_38B" \
--input-path "../input" \
--max-tokens 2048 \
--prompt $PROMPT

python "$PARENT_DIR/src/evaluate_e2e.py" \
--model-type "ovis2_34B" \
--input-path "../input" \
--max-tokens 2048 \
--prompt $PROMPT

python "$PARENT_DIR/src/evaluate_e2e.py" \
--model-type "Molmo_72B" \
--input-path "../input" \
--max-tokens 2048 \
--prompt $PROMPT