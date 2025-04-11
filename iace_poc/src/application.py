from concurrent.futures import ThreadPoolExecutor, as_completed
from collections import defaultdict
import threading

import time
from copy import deepcopy
from dataclasses import asdict
from PIL import Image
from pathlib import Path
from tqdm import tqdm
import pandas as pd
from convert_pdfs import convert_multiple_pdfs, find_pdfs_in_subfolders
from utils import merge_xlsx_outputs, create_markdowns_from_xlsx, postprocess_markdowns
import torch
from inference_engine.doclayout_yolo_custom_inference import YoloCustomInference
from vllm import LLM, SamplingParams
from vllm.utils import FlexibleArgumentParser
from inference_engine.vllm_inference import (
    run_internvl_78B,
    run_internvl_38B,
    run_qwen_vl2_5_72B,
    run_qwen_vl2_5_38B,
    run_ovis2_34B,
    run_molmo_72B,
)
from inference_engine.gemini_inference import call_gemini
from inference_engine.ovis_inference import init_ovis2, call_ovis2

vl_model_map = {
    "InternVL2_5_78B": run_internvl_78B,
    "InternVL2_5_38B": run_internvl_38B,
    "qwen_vl2_5_72B": run_qwen_vl2_5_72B,
    "qwen_vl2_5_38B": run_qwen_vl2_5_38B,
    "ovis2_34B": run_ovis2_34B,
    "Molmo_72B": run_molmo_72B,
    "gemini-2.0-flash-exp": call_gemini,
}


def main(args):

    print(f"🧿 IACE: Image-Aware Content Extraction\n")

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
            label_pos=args.layoutdet_labelpos,
        )

    # Preprocessing
    if not args.pdfconversion_skip:
        print("Starting data preprocessing...")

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
        print(f"🧠 Starting layout detection...")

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
        print(f"🪄 Starting VL OCR...")

        if "ovis" not in args.vlocr_model:
            if "gemini" not in args.vlocr_model:

                # Start model
                vl_model = args.vlocr_model
                if vl_model not in vl_model_map:
                    raise ValueError(f"Model type {vl_model} is not supported.")

                modality = "image"
                questions = [args.prompt]
                req_data = vl_model_map[vl_model](questions, modality, args)
                engine_args = asdict(req_data.engine_args) | {"seed": 0}
                llm = LLM(**engine_args)

                if req_data.lora_requests:
                    for lora_request in req_data.lora_requests:
                        llm.llm_engine.add_lora(lora_request=lora_request)

                prompts = [req_data.prompts[0]]  # hijack `prompts`

                sampling_params = SamplingParams(
                    temperature=args.temperature,
                    max_tokens=args.max_tokens,
                    stop_token_ids=None,
                )

            else:

                # Start model
                vl_model = args.vlocr_model
                if vl_model not in vl_model_map:
                    raise ValueError(f"Model type {vl_model} is not supported.")

                modality = "image"
                questions = [args.prompt]
                prompts = questions

        else:
            vl_model = args.vlocr_model
            llm = init_ovis2()
            modality = "image"
            questions = [args.prompt]
            prompts = questions

        # Prepare prompts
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

        unique_output_paths = defaultdict(
            lambda: {"image_names": [], "description": []}
        )
        prepared_prompts = []
        prepared_prompts_pths = []

        lock_output_paths = threading.Lock()
        lock_prepared_prompts = threading.Lock()

        def process_image(ipath):
            parent_path = ipath.parent.parent

            img = Image.open(ipath).convert("RGB")

            with lock_output_paths:
                if parent_path not in unique_output_paths:
                    unique_output_paths[parent_path] = {
                        "image_names": [],
                        "description": [],
                    }

            if "ovis" not in vl_model:
                if "gemini" not in vl_model:
                    inputs = {
                        "prompt": prompts[0],
                        "multi_modal_data": {modality: img},
                    }
                else:
                    inputs = {"model": vl_model, "contents": [prompts[0], img]}
            else:
                this_imgpath = deepcopy(ipath)
                inputs = (this_imgpath, prompts[0])

            with lock_prepared_prompts:
                prepared_prompts.append(inputs)
                prepared_prompts_pths.append(ipath)

        with ThreadPoolExecutor(max_workers=args.vlocr_maxworkers) as executor:
            futures = [executor.submit(process_image, ipath) for ipath in image_files]
            for _ in tqdm(
                as_completed(futures),
                total=len(futures),
                desc="🛠️  Preparing image-text prompts",
            ):
                pass

        # Generate responses
        tic = time.time()

        responses = []
        responses_pths = []

        # Serial processing
        if args.vlocr_batchsize == 1:

            for i, pmt in enumerate(
                tqdm(
                    prepared_prompts,
                    total=len(prepared_prompts),
                    desc="🧿 Extracting content",
                )
            ):
                if "ovis" not in vl_model:
                    if "gemini" not in vl_model:
                        outputs = llm.generate(pmt, sampling_params=sampling_params)
                    else:
                        if args.gemini_nlimit and ((i + 1) % args.gemini_nlimit == 0):

                            print("Pausing gemini API calls...")
                            time.sleep(args.gemini_timelimit)
                            print("Resuming gemini API calls...")

                        outputs = llm.models.generate_content(
                            model=pmt["model"], contents=pmt["contents"]
                        )
                else:
                    raise NotImplementedError("Not implemented for batchsize 1")

                generated_text = outputs.text.strip() if outputs.text else " "
                responses.append(generated_text)
                responses_pths.append(prepared_prompts_pths[i])

        # Batched processing
        elif args.vlocr_batchsize > 1:

            batched_prompts = [
                prepared_prompts[i : i + args.vlocr_batchsize]
                for i in range(0, len(prepared_prompts), args.vlocr_batchsize)
            ]
            batched_prompts_pths = [
                prepared_prompts_pths[i : i + args.vlocr_batchsize]
                for i in range(0, len(prepared_prompts_pths), args.vlocr_batchsize)
            ]

            for i, pmt_batch in enumerate(
                tqdm(
                    batched_prompts,
                    total=len(batched_prompts),
                    desc="🧿 Extracting content",
                )
            ):
                if "ovis" not in vl_model:
                    if "gemini" not in vl_model:
                        batched_outputs = llm.generate(
                            pmt_batch, sampling_params=sampling_params
                        )
                    else:
                        raise NotImplementedError(
                            "Gemini call not implemented for batchsize > 1"
                        )
                        # batched_outputs = llm.models.batch_generate_content(pmt_batch)

                    for j, rsp_batch in enumerate(batched_outputs):
                        for gen_txt in rsp_batch.outputs:
                            generated_text = gen_txt.text.strip()
                            responses.append(generated_text)
                            responses_pths.append(batched_prompts_pths[i][j])
                else:
                    # Ovis inference
                    batched_outputs = call_ovis2(
                        model=llm, batch_inputs=pmt_batch, args=args
                    )

                    for j, rsp_batch in enumerate(batched_outputs):
                        for gen_txt in rsp_batch:
                            generated_text = gen_txt.strip()
                            responses.append(generated_text)
                            responses_pths.append(batched_prompts_pths[i][j])

        else:
            raise ValueError("Invalid VL OCR batchsize")

        toc = time.time()

        print(f"⏳ VL OCR took {toc - tic:.6f} seconds\n")

        # Save outputs as xlsx
        for ipath, answers in zip(responses_pths, responses):

            unique_output_paths[ipath.parent.parent]["image_names"].append(ipath.name)
            unique_output_paths[ipath.parent.parent]["description"].append(answers)

        for this_path, data in unique_output_paths.items():

            img_names = data["image_names"]
            descr = data["description"]
            this_path_extension = Path(this_path) / args.vlocr_savefld_ext
            this_path_extension.mkdir(exist_ok=True)

            df = pd.DataFrame({"image name": img_names, "description": descr})
            df["page_num"] = df["image name"].str.extract(r"page_(\d+)").astype(int)
            df = df.sort_values(by="page_num").drop(columns="page_num")

            excel_filename = str(this_path_extension) + "/" + args.vlocr_model + ".xlsx"
            df.to_excel(excel_filename, index=False, header=True)

    if args.create_markdowns:
        print("Creating markdowns\n")
        create_markdowns_from_xlsx(folderpath=args.output_path)

    if args.merge_xlsx:
        print("Merging xlsx\n")
        merge_xlsx_outputs(folderpath=args.output_path)

    if args.create_markdowns_linked:
        print("Linking markdowns with image crops\n")
        postprocess_markdowns(
            folderpath=args.output_path,
            layoutdet_savefld_ext=args.layoutdet_savefld_ext,
            vlocr_savefld_ext=args.vlocr_savefld_ext,
        )

    print("All done. Existing.")


if __name__ == "__main__":
    parser = FlexibleArgumentParser(description="iace poc")

    # I/O paths
    parser.add_argument(
        "--input-path", required=True, type=str, help="Path to input PDF files"
    )
    parser.add_argument(
        "--output-path", required=True, type=str, help="Path for extraction results"
    )
    parser.add_argument(
        "--create-markdowns",
        default=False,
        required=False,
        type=bool,
        help="If True, generates .md files from xlsx VL OCR output",
    )
    parser.add_argument(
        "--create-markdowns-linked",
        default=False,
        required=False,
        type=bool,
        help="If True, generates .md files with linked images from xlsx VL OCR output",
    )
    parser.add_argument(
        "--merge-xlsx",
        default=False,
        required=False,
        type=bool,
        help="Merge xlsx outputs from different models into one xlsx",
    )

    # PDF conversion to img
    parser.add_argument(
        "--pdfconversion-dpi",
        default=200,
        required=False,
        type=int,
        help="PDF conversion quality (x-y)",
    )
    parser.add_argument(
        "--pdfconversion-workers",
        default=None,
        required=False,
        type=int,
        help="Num workers for pdf conversion. Defaults to as needed",
    )
    parser.add_argument(
        "--pdfconversion-threads",
        default=2,
        required=False,
        type=int,
        help="Num threads for single PDF conversion. Defaults to 2",
    )
    parser.add_argument(
        "--pdfconversion-uuids",
        default=False,
        required=False,
        type=bool,
        help="Generate output folders with uuids",
    )
    parser.add_argument(
        "--pdfconversion-skip",
        default=False,
        required=False,
        type=bool,
        help="Skip PDF conversion step",
    )

    # Layout detection
    parser.add_argument(
        "--layoutdet-savefld-ext",
        default="layout-detection",
        required=False,
        type=str,
        help="Folder name to save layout detection results",
    )
    parser.add_argument(
        "--layoutdet-savefrmt",
        default=".jpg",
        required=False,
        type=str,
        help="Image format for saving layout detection results",
    )
    parser.add_argument(
        "--layoutdet-model",
        default=None,
        required=True,
        type=str,
        help="Path to layout detection model",
    )
    parser.add_argument("--layoutdet-imgsz", default=1024, required=False, type=int)
    parser.add_argument(
        "--layoutdet-line-width",
        default=None,
        required=False,
        type=int,
        help="Bounding box line width",
    )
    parser.add_argument(
        "--layoutdet-boxcolor",
        default=(255, 0, 0),
        required=False,
        type=int,
        nargs="+",
        help="Bounding box frame color",
    )
    parser.add_argument(
        "--layoutdet-txtcolor",
        default=(255, 255, 255),
        required=False,
        type=int,
        nargs="+",
        help="Bounding box label color",
    )
    parser.add_argument(
        "--layoutdet-font-path",
        default="Arial.tff",
        required=False,
        type=str,
        help="Path to font for layout detection result",
    )
    parser.add_argument(
        "--layoutdet-font-size",
        default=None,
        required=False,
        type=int,
        help="Font size for bounding box labels",
    )
    parser.add_argument(
        "--layoutdet-labelpos",
        default="inside",
        required=False,
        type=str,
        help="Position the label annotation 'inside', 'outside' or 'dynamic'. Defaults to inside",
    )
    parser.add_argument(
        "--layoutdet-confidence",
        default=0.2,
        required=False,
        type=float,
        help="Omit detection below confidence. Defaults to 0.2",
    )
    parser.add_argument(
        "--layoutdet-classfilter",
        default=[3],
        required=False,
        type=int,
        nargs="+",
        help="Class ids to plot in results as bounding boxes. See layout detection model for id label correspondence",
    )
    parser.add_argument(
        "--layoutdet-enumerationtags",
        default=False,
        required=False,
        type=bool,
        help="Label bounding boxes with integer numbers",
    )
    parser.add_argument(
        "--layoutdet-batchsize",
        default=None,
        required=False,
        type=int,
        help="Batch size for layout detection",
    )
    parser.add_argument(
        "--layoutdet-device",
        default=None,
        required=False,
        type=str,
        help="Device for layout detection model",
    )
    parser.add_argument(
        "--layoutdet-skip",
        default=False,
        required=False,
        type=bool,
        help="Skip layout detection step",
    )

    # VL OCR
    parser.add_argument(
        "--vlocr-savefld-ext",
        default="vl-ocr",
        required=False,
        type=str,
        help="Folder name for vl ocr results",
    )
    parser.add_argument(
        "--vlocr-model",
        type=str,
        default="qwen_vl2_5_38B",
        choices=vl_model_map.keys(),
        help='Huggingface "model_type".',
        required=False,
    )
    parser.add_argument(
        "--gemini-apikey",
        default=None,
        required=False,
        type=str,
        help="Gemini API key, needed if model is gemini",
    )
    parser.add_argument(
        "--gemini-timelimit",
        default=61,
        required=False,
        type=int,
        help="Number of seconds to pause between API calls",
    )
    parser.add_argument(
        "--gemini-nlimit",
        default=None,
        required=False,
        type=int,
        help="Number of prompts to progress between pauses to API calls",
    )
    parser.add_argument(
        "--vlocr_maxworkers",
        type=int,
        default=10,
        required=False,
        help="Number of threads for preprocessing tasks",
    )
    parser.add_argument(
        "--vlocr-batchsize",
        type=int,
        default=1,
        required=False,
        help="Batch size for VL prompt",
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
        help="Creativity of VL model. Defaults to 0.0",
    )
    parser.add_argument(
        "--max-tokens",
        type=int,
        default=4092,
        required=False,
        help="Maximum number of response tokens. Defualts to 4092",
    )
    parser.add_argument(
        "--prompt", type=str, default=None, required=False, help="Prompt for VL OCR"
    )
    parser.add_argument("--vlocr-skip", default=False, required=False, type=bool)

    args = parser.parse_args()
    main(args)
