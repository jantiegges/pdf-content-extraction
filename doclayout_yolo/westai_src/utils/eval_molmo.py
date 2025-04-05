from transformers import AutoModelForCausalLM, AutoProcessor, GenerationConfig
from PIL import Image
import requests
import torch


def eval_molmo(images, folder_path, prompt):
    """
    Evaluates a list of PIL images using the Gemini Web API with a custom prompt
    and saves the results to a folder.

    Args:
        images (list): List of PIL Image objects.
        folder_path (str): Path to the folder where results will be saved.
        api_key (str): Your Gemini API key.
        prompt (str): Custom prompt to send with the images.

    Returns:
        None
    """

    # load the processor
    processor = AutoProcessor.from_pretrained(
        "allenai/Molmo-72B-0924",
        trust_remote_code=True,
        torch_dtype="auto",
        device_map="auto",
    )

    # load the model
    model = AutoModelForCausalLM.from_pretrained(
        "allenai/Molmo-72B-0924",
        trust_remote_code=True,
        torch_dtype="auto",
        device_map="auto",
    )

    # process the image and text
    inputs = processor.process(
        images=[images[0]],
        text="Describe this image.",
    )

    # move inputs to the correct device and make a batch of size 1
    inputs = {k: v.to(model.device).unsqueeze(0) for k, v in inputs.items()}

    # generate output; maximum 200 new tokens; stop generation when <|endoftext|> is generated
    output = model.generate_from_batch(
        inputs,
        GenerationConfig(max_new_tokens=200, stop_strings="<|endoftext|>"),
        tokenizer=processor.tokenizer,
    )

    # only get generated tokens; decode them to text
    generated_tokens = output[0, inputs["input_ids"].size(1) :]
    generated_text = processor.tokenizer.decode(
        generated_tokens, skip_special_tokens=True
    )

    # print the generated text
    print(generated_text)

    return generated_text
