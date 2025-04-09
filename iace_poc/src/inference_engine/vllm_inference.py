from transformers import AutoTokenizer
from vllm import LLM
import logging

model_folderpath = "models"


# InternVL InternVL2.5-78B-MPO
def run_InternVL2_5_78B_MPO(questions: list[str], modality: str, args):
    assert modality == "image"
    logging.getLogger("vllm").setLevel(logging.WARNING)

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
def run_InternVL2_5_38B_MPO(questions: list[str], modality: str, args):
    assert modality == "image"
    logging.getLogger("vllm").setLevel(logging.WARNING)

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
def run_qwen_vl2_5_72B(questions: list[str], modality: str, args):

    assert modality == "image"
    logging.getLogger("vllm").setLevel(logging.WARNING)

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
def run_qwen_vl2_5_38B(questions: list[str], modality: str, args):

    assert modality == "image"
    logging.getLogger("vllm").setLevel(logging.WARNING)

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
def run_qwen2_5_vl(questions: list[str], modality: str, args):

    assert modality == "image"
    logging.getLogger("vllm").setLevel(logging.WARNING)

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
def run_Molmo_72B(questions: list[str], modality: str, args):
    assert modality == "image"
    logging.getLogger("vllm").setLevel(logging.WARNING)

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
def run_ovis2_34B(questions: list[str], modality: str, args):
    assert modality == "image"
    logging.getLogger("vllm").setLevel(logging.WARNING)

    model_name = model_folderpath + "/ovis2_34B"

    llm = LLM(
        model=model_name,
        max_model_len=4096,
        disable_mm_preprocessor_cache=args.disable_mm_preprocessor_cache,
    )

    prompts = [f"<image>\n{question}\n:" for question in questions]
    stop_token_ids = None
    return llm, prompts, stop_token_ids
