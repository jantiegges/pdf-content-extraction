import time
from PIL import Image
from pathlib import Path
import torch
from tqdm import tqdm
from convert_pdfs import convert_multiple_pdfs, find_pdfs_in_subfolders
from inference_engine.doclayout_yolo_custom_inference import YoloCustomInference
from vllm import LLM, SamplingParams
from vllm.utils import FlexibleArgumentParser
from inference_engine.vllm_inference import (
    run_InternVL2_5_78B_MPO,
    run_InternVL2_5_38B_MPO,
    run_qwen_vl2_5_72B,
    run_qwen_vl2_5_38B,
    run_ovis2_34B,
    run_Molmo_72B,
)

vl_model_map = {
    "InternVL2_5_78B_MPO": run_InternVL2_5_78B_MPO,
    "InternVL2_5_38B_MPO": run_InternVL2_5_38B_MPO,
    "qwen_vl2_5_72B": run_qwen_vl2_5_72B,
    "qwen_vl2_5_38B": run_qwen_vl2_5_38B,
    "ovis2_34B": run_ovis2_34B,
    "Molmo_72B": run_Molmo_72B,
}


def main(args):

    print("🧿 IACE: Image-Aware Content Extraction\n")

    # Init layout detection model
    if not args.layoutdet_skip:
        layoutdet_model = YoloCustomInference(
            model_path=args.layoutdet_model,
            confidence=args.layoutdet_confidence,
            device=args.layoutdet_device,
            image_size=args.layoutdet_imgsz,
            line_width=args.layoutdet_line_width,
            font=args.layoutdet_font_path,
            font_size=args.layoutdet_font_size,
            batch_size=args.layoutdet_batchsize,
            save_folder_extension=args.layoutdet_savefld_ext,
            save_format=args.layoutdet_savefrmt,
            class_filter=args.layoutdet_classfilter,
            enumeration_tags=args.layoutdet_enumerationtags,
            box_color=args.layoutdet_boxcolor,
            txt_color=args.layoutdet_txtcolor,
        )

    # Preprocessing
    if not args.pdfconversion_skip:
        print("📥 Starting data preprocessing...")

        pdf_file_paths = find_pdfs_in_subfolders(args.input_path)

        tic = time.time()
        convert_multiple_pdfs(
            pdf_paths=pdf_file_paths,
            output_folder=args.output_path,
            dpi=args.pdfconversion_dpi,
            max_workers=(
                args.pdfconversion_workers
                if args.pdfconversion_workers
                else len(pdf_file_paths)
            ),
            max_threads=args.pdfconversion_threads,
            gen_uuids=args.pdfconversion_uuids,
        )
        toc = time.time()

        print(f"⏳ Processing took {toc - tic:.6f} seconds\n")

    # Layout detection
    if not args.layoutdet_skip:
        print("🧠 Starting layout detection...")

        # Predict
        images = [
            Image.open(f)
            for d in Path(args.output_path).iterdir()
            if d.is_dir()
            for f in d.glob("*")
            if f.suffix.lower() in [".jpg", ".jpeg", ".png"]
        ]

        tic = time.time()
        det_res = layoutdet_model.predict_images(
            input_images=images,
        )
        toc = time.time()

        print(f"⏳ Detection took {toc - tic:.6f} seconds")

        # Save
        layoutdet_model.save_results(
            results=det_res,
        )
        save_toc = time.time()

        del layoutdet_model
        torch.cuda.empty_cache()

        print(f"⏳ Saving results took {save_toc - toc:.6f} seconds\n")

    # VL OCR
    if not args.vlocr_skip:
        print("🧿 Starting VL OCR...")

        # Init vision language model
        vl_model = args.vlocr_model
        if vl_model not in vl_model_map:
            raise ValueError(f"Model type {vl_model} is not supported.")

        modality = "image"
        questions = [args.prompt]
        llm, prompts, stop_token_ids = vl_model_map[vl_model](questions, modality)
        prompts = [prompts[0]]  # hijack `prompts`

        # Prepare prompts
        sampling_params = SamplingParams(
            temperature=args.temperature,
            max_tokens=args.max_tokens,
            stop_token_ids=stop_token_ids,
        )

        image_files = [
            f
            for f in Path(args.output_path).rglob("*")
            if f.is_dir() and f.name == args.layoutdet_savefld_ext
            for f in f.glob("*")
            if f.suffix.lower()
            in [
                args.layoutdet_savefrmt,
            ]
        ]

        prepared_prompts = []

        for ipath in image_files:

            img = Image.open(ipath).convert("RGB")
            inputs = {
                "prompt": prompts[0],
                "multi_modal_data": {modality: img},
            }
            prepared_prompts.append(inputs)

        tic = time.time()

        responses = []

        # Serial processing
        if args.vlocr_batchsize == 1:

            for pmt in tqdm(
                prepared_prompts,
                total=len(prepared_prompts),
                desc="🧿  Extracting content",
            ):
                outputs = llm.generate(pmt, sampling_params=sampling_params)

                for o in outputs:
                    generated_text = o.outputs[0].text.strip()
                    responses.append(generated_text)
                    print(generated_text)

        # Batched processing
        elif args.vlocr_batchsize > 1:

            batched_prompts = [
                prepared_prompts[i : i + args.vlocr_batchsize]
                for i in range(0, len(prepared_prompts), args.vlocr_batchsize)
            ]

            for pmt_batch in tqdm(
                batched_prompts,
                total=len(batched_prompts),
                desc="🧿  Extracting content",
            ):
                batched_outputs = llm.generate(
                    pmt_batch, sampling_params=sampling_params
                )

                for rsp_batch in batched_outputs:
                    for gen_txt in rsp_batch.outputs:
                        generated_text = gen_txt.text.strip()
                        responses.append(generated_text)
                        print(generated_text)

        else:
            pass

        toc = time.time()

        print(f"⏳ VL OCR took {toc - tic:.6f} seconds")

    print("✳️ All done. Existing.")


if __name__ == "__main__":
    parser = FlexibleArgumentParser(description="iace poc")

    # I/O paths
    parser.add_argument(
        "--input-path",
        required=True,
        type=str,
    )
    parser.add_argument("--output-path", required=True, type=str)

    # PDF conversion to img
    parser.add_argument("--pdfconversion-dpi", default=200, required=False, type=int)
    parser.add_argument(
        "--pdfconversion-workers", default=None, required=False, type=int
    )
    parser.add_argument("--pdfconversion-threads", default=2, required=False, type=int)
    parser.add_argument(
        "--pdfconversion-uuids", default=False, required=False, type=bool
    )
    parser.add_argument(
        "--pdfconversion-skip", default=False, required=False, type=bool
    )

    # Layout detection
    parser.add_argument(
        "--layoutdet-savefld_ext", default="layout-detection", required=False, type=str
    )
    parser.add_argument(
        "--layoutdet-savefrmt", default=".jpg", required=False, type=str
    )
    parser.add_argument(
        "--layoutdet-model",
        default=None,
        required=True,
        type=str,
    )
    parser.add_argument("--layoutdet-imgsz", default=1024, required=False, type=int)
    parser.add_argument("--layoutdet-line-width", default=6, required=False, type=int)
    parser.add_argument(
        "--layoutdet-boxcolor",
        default=(255, 0, 0),
        required=False,
        type=int,
        nargs="+",
    )
    parser.add_argument(
        "--layoutdet-txtcolor",
        default=(255, 255, 255),
        required=False,
        type=int,
        nargs="+",
    )
    parser.add_argument(
        "--layoutdet-font-path", default="Arial.tff", required=False, type=str
    )
    parser.add_argument("--layoutdet-font-size", default=30, required=False, type=int)
    parser.add_argument(
        "--layoutdet-confidence", default=0.2, required=False, type=float
    )
    parser.add_argument(
        "--layoutdet-classfilter",
        default=[3],
        required=False,
        type=int,
        nargs="+",
        help="class ids to plot in results",
    )
    parser.add_argument(
        "--layoutdet-enumerationtags", default=False, required=False, type=bool
    )
    parser.add_argument("--layoutdet-batchsize", default=None, required=False, type=int)
    parser.add_argument("--layoutdet-device", default=None, required=False, type=str)
    parser.add_argument("--layoutdet-skip", default=False, required=False, type=bool)

    # VL OCR
    parser.add_argument(
        "--vlocr-model",
        type=str,
        default="qwen2_vl",
        choices=vl_model_map.keys(),
        help='Huggingface "model_type".',
        required=False,
    )
    parser.add_argument(
        "--vlocr-batchsize",
        type=int,
        default=1,
        required=False,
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
        default=4092,
        required=False,
    )
    parser.add_argument(
        "--prompt",
        type=str,
        default=None,
        required=False,
    )
    parser.add_argument("--vlocr-skip", default=False, required=False, type=bool)

    args = parser.parse_args()
    main(args)
