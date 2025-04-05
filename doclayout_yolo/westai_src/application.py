import argparse
from utils.utilities import (
    PIL_from_jpgs_tmp_folder,
    pdf_to_jpgs_tmp_folder,
    save_annotated_results,
)
from utils.eval_molmo import eval_molmo
import shutil
from inference_engine.yolo_custom_inference import YoloCustomInference


def main():
    parser = argparse.ArgumentParser(description="WestAI DocSynth Evaluator.")
    parser.add_argument(
        "--model",
        default="/home/dny/ws/docsynth/westai_src/models/doclayout_yolo_doctstructbench_imgsz1024.pt",
        required=True,
        type=str,
    )
    parser.add_argument(
        "--pdf-path",
        default="/home/dny/ws/docsynth/westai_src/input",
        required=False,
        type=str,
    )
    parser.add_argument("--res-path", default="output", required=False, type=str)
    parser.add_argument("--tmp-path", default="output", required=False, type=str)
    parser.add_argument("--imgsz", default=1024, required=False, type=int)
    parser.add_argument("--line-width", default=5, required=False, type=int)
    parser.add_argument("--font-size", default=20, required=False, type=int)
    parser.add_argument("--conf", default=0.2, required=False, type=float)
    parser.add_argument("--device", default=None, required=False, type=str)
    args = parser.parse_args()

    model_engine = YoloCustomInference(
        model_path=args.model,
        confidence=args.conf,
        device=args.device,
        image_size=args.imgsz,
        line_width=args.line_width,
        font_size=args.font_size,
    )

    print("Converting PDF to images...")
    pdf_to_jpgs_tmp_folder(pdf_path=args.pdf_path, tmp_path=args.tmp_path)

    print("Inference on images...")
    pils = PIL_from_jpgs_tmp_folder(tmp_path=args.tmp_path)
    results = model_engine.predict_images(pils)

    print("Saving results...")
    save_annotated_results(results, args.res_path)

    print("Removing tmp folder...")
    shutil.rmtree(args.tmp_path)
    print("All done.")


if __name__ == "__main__":
    main()
