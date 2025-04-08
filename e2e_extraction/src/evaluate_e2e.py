from transformers import AutoTokenizer
from vllm import LLM, SamplingParams
from vllm.utils import FlexibleArgumentParser
from PIL import Image
import os
import pandas as pd

model_folderpath = "../models"

# # LLaVA-OneVision 8B
# def run_llava_onevision8(questions: list[str], modality: str):

#     assert modality == "image"

#     prompts = [
#         f"<|im_start|>user <image>\n{question}<|im_end|> \
#     <|im_start|>assistant\n"
#         for question in questions
#     ]

#     llm = LLM(
#         model=model_folderpath + "/llava-onevision_8B",
#         max_model_len=16384,
#         disable_mm_preprocessor_cache=args.disable_mm_preprocessor_cache,
#     )
#     stop_token_ids = None
#     return llm, prompts, stop_token_ids


# # LLaVA-OneVision 72B
# def run_llava_onevision72(questions: list[str], modality: str):

#     assert modality == "image"

#     prompts = [
#         f"<|im_start|>user <image>\n{question}<|im_end|> \
#     <|im_start|>assistant\n"
#         for question in questions
#     ]

#     llm = LLM(
#         model=model_folderpath + "/llava-onevision_72B",
#         max_model_len=16384,
#         tensor_parallel_size=2,
#         disable_mm_preprocessor_cache=args.disable_mm_preprocessor_cache,
#     )
#     stop_token_ids = None
#     return llm, prompts, stop_token_ids


# # Qwen25-VL 7B
# def run_qwen2_vl(questions: list[str], modality: str):

#     assert modality == "image"

#     model_name = model_folderpath + "/qwen_vl2_5_7B"

#     llm = LLM(
#         model=model_name,
#         max_model_len=4096,
#         max_num_seqs=5,
#         # Note - mm_processor_kwargs can also be passed to generate/chat calls
#         mm_processor_kwargs={
#             "min_pixels": 28 * 28,
#             "max_pixels": 1280 * 28 * 28,
#         },
#         disable_mm_preprocessor_cache=args.disable_mm_preprocessor_cache,
#     )

#     placeholder = "<|image_pad|>"

#     prompts = [
#         (
#             "<|im_start|>system\nYou are a helpful assistant.<|im_end|>\n"
#             f"<|im_start|>user\n<|vision_start|>{placeholder}<|vision_end|>"
#             f"{question}<|im_end|>\n"
#             "<|im_start|>assistant\n"
#         )
#         for question in questions
#     ]
#     stop_token_ids = None
#     return llm, prompts, stop_token_ids
#
# # Deepseek-VL2
# def run_deepseek_vl2(questions: list[str], modality: str):
#     assert modality == "image"

#     model_name = model_folderpath + "/deepseek-vl2-small"

#     llm = LLM(
#         model=model_name,
#         max_model_len=4096,
#         max_num_seqs=2,
#         disable_mm_preprocessor_cache=args.disable_mm_preprocessor_cache,
#         hf_overrides={"architectures": ["DeepseekVLV2ForCausalLM"]},
#     )

#     prompts = [
#         f"<|User|>: <image>\n{question}\n\n<|Assistant|>:" for question in questions
#     ]
#     stop_token_ids = None
#     return llm, prompts, stop_token_ids


# InternVL InternVL2.5-78B-MPO
def run_InternVL2_5_78B_MPO(questions: list[str], modality: str):
    assert modality == "image"

    model_name = model_folderpath + "/InternVL2_5_78B_MPO"

    llm = LLM(
        model=model_name,
        trust_remote_code=True,
        max_model_len=4096,
        disable_mm_preprocessor_cache=args.disable_mm_preprocessor_cache,
    )

    tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=True)
    messages = [
        [{"role": "user", "content": f"<image>\n{question}"}] for question in questions
    ]
    prompts = tokenizer.apply_chat_template(
        messages, tokenize=False, add_generation_prompt=True
    )

    # Stop tokens for InternVL
    # models variants may have different stop tokens
    # please refer to the model card for the correct "stop words":
    # https://huggingface.co/OpenGVLab/InternVL2-2B/blob/main/conversation.py
    stop_tokens = ["<|endoftext|>", "<|im_start|>", "<|im_end|>", "<|end|>"]
    stop_token_ids = [tokenizer.convert_tokens_to_ids(i) for i in stop_tokens]
    return llm, prompts, stop_token_ids


# InternVL InternVL2.5-38B-MPO
def run_InternVL2_5_38B_MPO(questions: list[str], modality: str):
    assert modality == "image"

    model_name = model_folderpath + "/InternVL2_5_38B_MPO"

    llm = LLM(
        model=model_name,
        trust_remote_code=True,
        max_model_len=4096,
        disable_mm_preprocessor_cache=args.disable_mm_preprocessor_cache,
    )

    tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=True)
    messages = [
        [{"role": "user", "content": f"<image>\n{question}"}] for question in questions
    ]
    prompts = tokenizer.apply_chat_template(
        messages, tokenize=False, add_generation_prompt=True
    )

    # Stop tokens for InternVL
    # models variants may have different stop tokens
    # please refer to the model card for the correct "stop words":
    # https://huggingface.co/OpenGVLab/InternVL2-2B/blob/main/conversation.py
    stop_tokens = ["<|endoftext|>", "<|im_start|>", "<|im_end|>", "<|end|>"]
    stop_token_ids = [tokenizer.convert_tokens_to_ids(i) for i in stop_tokens]
    return llm, prompts, stop_token_ids


# Qwen2.5-VL 72B
def run_qwen_vl2_5_72B(questions: list[str], modality: str):

    assert modality == "image"

    model_name = model_folderpath + "/qwen_vl2_5_72B"

    llm = LLM(
        model=model_name,
        max_model_len=4096,
        max_num_seqs=5,
        mm_processor_kwargs={
            "min_pixels": 28 * 28,
            "max_pixels": 1280 * 28 * 28,
            "fps": 1,
        },
        tensor_parallel_size=2,
        disable_mm_preprocessor_cache=args.disable_mm_preprocessor_cache,
    )

    placeholder = "<|image_pad|>"

    prompts = [
        (
            "<|im_start|>system\nYou are a helpful assistant.<|im_end|>\n"
            f"<|im_start|>user\n<|vision_start|>{placeholder}<|vision_end|>"
            f"{question}<|im_end|>\n"
            "<|im_start|>assistant\n"
        )
        for question in questions
    ]
    stop_token_ids = None
    return llm, prompts, stop_token_ids


# Qwen2.5-VL 38B
def run_qwen_vl2_5_38B(questions: list[str], modality: str):

    assert modality == "image"

    model_name = model_folderpath + "/qwen_vl2_5_38B"

    llm = LLM(
        model=model_name,
        max_model_len=4096,
        max_num_seqs=5,
        mm_processor_kwargs={
            "min_pixels": 28 * 28,
            "max_pixels": 1280 * 28 * 28,
            "fps": 1,
        },
        tensor_parallel_size=2,
        disable_mm_preprocessor_cache=args.disable_mm_preprocessor_cache,
    )

    placeholder = "<|image_pad|>"

    prompts = [
        (
            "<|im_start|>system\nYou are a helpful assistant.<|im_end|>\n"
            f"<|im_start|>user\n<|vision_start|>{placeholder}<|vision_end|>"
            f"{question}<|im_end|>\n"
            "<|im_start|>assistant\n"
        )
        for question in questions
    ]
    stop_token_ids = None
    return llm, prompts, stop_token_ids


# Qwen2.5-VL
def run_qwen2_5_vl(questions: list[str], modality: str):

    assert modality == "image"

    model_name = model_folderpath + "/qwen_vl2_5_72B"

    llm = LLM(
        model=model_name,
        max_model_len=4096,
        max_num_seqs=5,
        mm_processor_kwargs={
            "min_pixels": 28 * 28,
            "max_pixels": 1280 * 28 * 28,
            "fps": 1,
        },
        tensor_parallel_size=2,
        disable_mm_preprocessor_cache=args.disable_mm_preprocessor_cache,
    )

    placeholder = "<|image_pad|>"

    prompts = [
        (
            "<|im_start|>system\nYou are a helpful assistant.<|im_end|>\n"
            f"<|im_start|>user\n<|vision_start|>{placeholder}<|vision_end|>"
            f"{question}<|im_end|>\n"
            "<|im_start|>assistant\n"
        )
        for question in questions
    ]
    stop_token_ids = None
    return llm, prompts, stop_token_ids


# Molmo 72B
def run_Molmo_72B(questions: list[str], modality: str):
    assert modality == "image"

    model_name = model_folderpath + "/Molmo_72B"

    llm = LLM(
        model=model_name,
        trust_remote_code=True,
        max_model_len=4096,
        disable_mm_preprocessor_cache=args.disable_mm_preprocessor_cache,
    )

    tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=True)
    messages = [[{f"<image>\n{question}"}] for question in questions]
    prompts = tokenizer.apply_chat_template(
        messages, tokenize=False, add_generation_prompt=True
    )

    stop_tokens = ["<|endoftext|>"]
    stop_token_ids = [tokenizer.convert_tokens_to_ids(i) for i in stop_tokens]
    return llm, prompts, stop_token_ids


# Ovis2 34B
def run_ovis2_34B(questions: list[str], modality: str):
    assert modality == "image"

    model_name = model_folderpath + "/ovis2_34B"

    llm = LLM(
        model=model_name,
        max_model_len=4096,
        disable_mm_preprocessor_cache=args.disable_mm_preprocessor_cache,
    )

    prompts = [f"<image>\n{question}\n:" for question in questions]
    stop_token_ids = None
    return llm, prompts, stop_token_ids


model_map = {
    "InternVL2_5_78B_MPO": run_InternVL2_5_78B_MPO,
    "InternVL2_5_38B_MPO": run_InternVL2_5_38B_MPO,
    "qwen_vl2_5_72B": run_qwen_vl2_5_72B,
    "qwen_vl2_5_38B": run_qwen_vl2_5_38B,
    "ovis2_34B": run_ovis2_34B,  # 7B
    "Molmo_72B": run_Molmo_72B,  # 8B
    # "deepseek_vl_v2_16B": run_deepseek_vl2,  # 16B
    # "InternVL2_5_38B": run_internvl38,  # 38B
    # "InternVL2_5_8B": run_internvl8,  # 8B
    # "qwen2_5_vl_72B": run_qwen2_5_vl,  # 72B
    # "llava-onevision72_72B": run_llava_onevision72,  # 72B
}


def main(args):

    # Model
    model = args.model_type
    if model not in model_map:
        raise ValueError(f"Model type {model} is not supported.")

    modality = "image"
    questions = [args.prompt]
    llm, prompts, stop_token_ids = model_map[model](questions, modality)
    prompts = [prompts[0]]  # hijack `prompts`

    # Parameters
    sampling_params = SamplingParams(
        temperature=args.temperature,
        max_tokens=args.max_tokens,
        stop_token_ids=stop_token_ids,
    )

    # Iterate over all folders
    if not os.path.isdir(args.input_path):
        print(f"The provided path '{args.input_path}' is not a valid directory.")
        return

    for folder_name in os.listdir(args.input_path):

        folder_path = os.path.join(args.input_path, folder_name)

        if os.path.isdir(folder_path):

            all_inputs = []
            all_responses = []
            all_image_names = []

            # Iterate over all jpgs
            for file_name in sorted(os.listdir(folder_path)):

                if file_name.lower().endswith(".jpg"):

                    all_image_names.append(file_name)

                    image_path: str = os.path.join(folder_path, file_name)

                    try:
                        img = Image.open(image_path).convert("RGB")

                        inputs = {
                            "prompt": prompts[0],
                            "multi_modal_data": {modality: img},
                        }

                        all_inputs.append(inputs)

                    except Exception as e:
                        print(f"Error loading {file_name}: {e}")

            # Single inference
            if args.time_generate:
                import time

                start_time = time.time()
                outputs = llm.generate(inputs, sampling_params=sampling_params)
                elapsed_time = time.time() - start_time
                print("-- generate time = {}".format(elapsed_time))

            else:

                for inpt in all_inputs:

                    outputs = llm.generate(inpt, sampling_params=sampling_params)

                    for o in outputs:
                        generated_text = o.outputs[0].text
                        all_responses.append(generated_text)
                        print(generated_text)

            # Convert list to DataFrame
            df = pd.DataFrame(
                {"image name": all_image_names, "description": all_responses}
            )

            # Write to Excel file
            excel_filename = folder_path + "/output_" + args.model_type + ".xlsx"
            df.to_excel(excel_filename, index=False, header=True)


if __name__ == "__main__":
    parser = FlexibleArgumentParser(
        description="Offline inference with vision language models for text generation"
    )
    parser.add_argument(
        "--model-type",
        "-m",
        type=str,
        default="qwen2_vl",
        choices=model_map.keys(),
        help='Huggingface "model_type".',
    )
    parser.add_argument(
        "--input-path",
        type=str,
        default=None,
        required=True,
    )
    parser.add_argument(
        "--time-generate",
        action="store_true",
        help="If True, then print the total generate() call time",
    )
    parser.add_argument(
        "--disable-mm-preprocessor-cache",
        action="store_true",
        help="If True, disables caching of multi-modal preprocessor/mapper.",
    )
    parser.add_argument(
        "--temperature",
        type=float,
        default=0.0,
        required=False,
    )
    parser.add_argument(
        "--max-tokens",
        type=int,
        default=500,
        required=False,
    )
    parser.add_argument(
        "--prompt",
        type=str,
        default=None,
        required=True,
    )

    args = parser.parse_args()
    main(args)
