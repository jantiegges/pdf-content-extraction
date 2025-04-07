import argparse
from inference_engine.doclayout_yolo_custom_inference import YoloCustomInference
from convert_pdfs import convert_multiple_pdfs, find_pdfs_in_subfolders
import time
from PIL import Image
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="i-ace poc application")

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
        "--layoutdet-save_frmt", default=".jpg", required=False, type=str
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
        "--layoutdet_classfilter",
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

    args = parser.parse_args()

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
            save_format=args.layoutdet_save_frmt,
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

        print(f"⏳ Saving results took {save_toc - toc:.6f} seconds\n")

    print("✳️ All done. Existing.")


if __name__ == "__main__":
    main()
