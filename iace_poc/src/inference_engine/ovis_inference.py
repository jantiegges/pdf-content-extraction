import torch
from PIL import Image
from transformers import AutoModelForCausalLM

model_folderpath = "models"


def init_ovis2():

    model_name = model_folderpath + "/ovis2_34B"

    # model = AutoModelForCausalLM.from_pretrained(
    #     model_name,
    #     torch_dtype=torch.bfloat16,
    #     multimodal_max_length=32768,
    #     trust_remote_code=True,
    # ).cuda()

    model = model_name

    return model


def call_ovis2(model, batch_inputs, args) -> list:

    # text_tokenizer = model.get_text_tokenizer()
    # visual_tokenizer = model.get_visual_tokenizer()

    text_tokenizer = model
    visual_tokenizer = model

    batch_input_ids = []
    batch_attention_mask = []
    batch_pixel_values = []

    for image_path, text in batch_inputs:
        image = Image.open(image_path)
        query = f"<image>\n{text}"
        # _ = prompt
        _, input_ids, pixel_values = model.preprocess_inputs(
            query, [image], max_partition=9
        )
        attention_mask = torch.ne(input_ids, text_tokenizer.pad_token_id)
        batch_input_ids.append(input_ids.to(device=model.device))
        batch_attention_mask.append(attention_mask.to(device=model.device))
        batch_pixel_values.append(
            pixel_values.to(
                dtype=visual_tokenizer.dtype, device=visual_tokenizer.device
            )
        )

    batch_input_ids = torch.nn.utils.rnn.pad_sequence(
        [i.flip(dims=[0]) for i in batch_input_ids], batch_first=True, padding_value=0.0
    ).flip(dims=[1])
    batch_input_ids = batch_input_ids[:, -model.config.multimodal_max_length :]
    batch_attention_mask = torch.nn.utils.rnn.pad_sequence(
        [i.flip(dims=[0]) for i in batch_attention_mask],
        batch_first=True,
        padding_value=False,
    ).flip(dims=[1])
    batch_attention_mask = batch_attention_mask[
        :, -model.config.multimodal_max_length :
    ]

    # generate outputs
    with torch.inference_mode():
        gen_kwargs = dict(
            max_new_tokens=args.max_tokens,
            do_sample=False,
            top_p=None,
            top_k=None,
            temperature=args.temperature,
            repetition_penalty=None,
            eos_token_id=model.generation_config.eos_token_id,
            pad_token_id=text_tokenizer.pad_token_id,
            use_cache=True,
        )
        output_ids = model.generate(
            batch_input_ids,
            pixel_values=batch_pixel_values,
            attention_mask=batch_attention_mask,
            **gen_kwargs,
        )

    batched_outputs = []

    for i in range(len(batch_inputs)):
        output = text_tokenizer.decode(output_ids[i], skip_special_tokens=True)
        batched_outputs.append(output)
        # print(f"Output {i + 1}:\n{output}\n")

    return batched_outputs
