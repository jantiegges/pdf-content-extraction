import time
import os
from vllm import LLM, SamplingParams
from PIL import Image
from docling_core.types.doc import DoclingDocument
from docling_core.types.doc.document import DocTagsDocument
from vllm.utils import FlexibleArgumentParser
from pathlib import Path


def main(args):

    MODEL_PATH = "../models" + "/SmolDocling256Mpreview"
    output_dir = os.path.join(args.input_path, "markdowns_docling")

    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)

    # Initialize LLM
    llm = LLM(model=MODEL_PATH, limit_mm_per_prompt={"image": 1})

    sampling_params = SamplingParams(
        temperature=args.temperature, max_tokens=args.max_tokens
    )

    chat_template = (
        f"<|im_start|>User:<image>{args.prompt}<end_of_utterance> Assistant:"
    )

    image_files = sorted(
        [
            f
            for f in os.listdir(args.input_path)
            if f.lower().endswith((".png", ".jpg", ".jpeg"))
        ]
    )

    # start_time = time.time()
    # total_tokens = 0

    for idx, img_file in enumerate(image_files, 1):
        img_path = os.path.join(args.input_path, img_file)
        image = Image.open(img_path).convert("RGB")

        llm_input = {"prompt": chat_template, "multi_modal_data": {"image": image}}
        output = llm.generate([llm_input], sampling_params=sampling_params)[0]

        doctags = output.outputs[0].text
        img_fn = os.path.splitext(img_file)[0]
        output_filename = img_fn + ".dt"
        output_path = os.path.join(output_dir, output_filename)

        with open(output_path, "w", encoding="utf-8") as f:
            f.write(doctags)

        # To convert to Docling Document, MD, HTML, etc.:
        doctags_doc = DocTagsDocument.from_doctags_and_image_pairs([doctags], [image])
        doc = DoclingDocument(name="Document")
        doc.load_from_doctags(doctags_doc)
        # export as any format
        # HTML
        # doc.save_as_html(output_file)
        # MD
        output_filename_md = img_fn + ".md"
        output_path_md = Path(os.path.join(output_dir, output_filename_md))
        doc.save_as_markdown(output_path_md)

    # print(f"Total time: {time.time() - start_time:.2f} sec")


if __name__ == "__main__":
    parser = FlexibleArgumentParser(description="Docling inference")
    parser.add_argument(
        "--input-path",
        type=str,
        default=None,
        required=True,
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
        default=8192,
        required=False,
    )
    parser.add_argument(
        "--prompt",
        type=str,
        default="Convert page to Docling.",
        required=False,
    )

    args = parser.parse_args()
    main(args)
