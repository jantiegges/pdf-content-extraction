import streamlit as st
import matplotlib.pyplot as plt
from PIL import Image
from typing import Any, Tuple, NoReturn, List
import argparse
from utils.utilities import (
    PIL_from_jpgs_tmp_folder,
    pdf_to_jpgs_tmp_folder,
    save_annotated_results,
)
import shutil
from inference_engine.yolo_custom_inference import YoloCustomInference

# Set default plot size in browser GUI
PLOT_SIZE: Tuple[int, int] = (5, 5)

def update_gui_plots(
    orig_imgs: List[Image.Image], annot_imgs: List[Image.Image], container
) -> NoReturn:
    with container.container():
        col1, col2 = st.columns(2)
        with col1:
            if orig_imgs:
                st.subheader("Plot 1: Original")
                plot_image1(orig_imgs[0], PLOT_SIZE)
        with col2:
            if annot_imgs:
                st.subheader("Plot 2: Detections")
                plot_image2(annot_imgs[0], PLOT_SIZE)


def plot_image1(image: Image.Image, size: Tuple[int, int]) -> NoReturn:
    fig, ax = plt.subplots(figsize=size)
    ax.imshow(image)
    ax.axis("off")
    st.pyplot(fig)


def plot_image2(image: Image.Image, size: Tuple[int, int]) -> NoReturn:
    fig, ax = plt.subplots(figsize=size)
    ax.imshow(image)
    ax.axis("off")
    st.pyplot(fig)

def display_gallery(left_images, right_images, cols=2):
    """Zeigt eine Galerie von Bildpaaren in Streamlit an."""
    num_images = min(len(left_images), len(right_images))
    
    for i in range(num_images):
        cols_list = st.columns(cols)
        with cols_list[0]:
            st.image(left_images[i], use_container_width=True, caption=f"Left {i+1}")
        with cols_list[1]:
            st.image(right_images[i], use_container_width=True, caption=f"Right {i+1}")


def main():
    parser = argparse.ArgumentParser(description="WestAI DocSynth Evaluator.")
    parser.add_argument("--model", default=None, required=True, type=str)
    parser.add_argument("--pdf-path", default=None, required=True, type=str)
    parser.add_argument("--res-path", default="output", required=False, type=str)
    parser.add_argument("--tmp-path", default="output", required=False, type=str)
    parser.add_argument("--imgsz", default=1024, required=False, type=int)
    parser.add_argument("--line-width", default=5, required=False, type=int)
    parser.add_argument("--font-size", default=20, required=False, type=int)
    parser.add_argument("--conf", default=0.2, required=False, type=float)
    parser.add_argument("--device", default=None, required=False, type=str)
    args = parser.parse_args()

    model_engine = YoloCustomInference(
        model_path=args.model, confidence=args.conf, device=args.device, image_size=args.imgsz, line_width=args.line_width, font_size=args.font_size
    )

    st.title("WestAI DocSynth Evaluator")

    pils = None
    results = None

    uploaded_file: Any = st.file_uploader(
        "Select a PDF file", type=["pdf"], accept_multiple_files=False
    )

    if uploaded_file is not None:
        st.success(f"File selected: {uploaded_file.name}")

        if st.button("Progress file"):

            preview_plots_container = st.empty()

            st.info(("Converting PDF to images..."))
            pdf_to_jpgs_tmp_folder(pdf_path=args.pdf_path, tmp_path=args.tmp_path)

            st.info(("Inference on images..."))
            pils = PIL_from_jpgs_tmp_folder(tmp_path=args.tmp_path)
            update_gui_plots(pils, None, preview_plots_container)
            results = model_engine.predict_images(pils)
            update_gui_plots(None, results, preview_plots_container)

            st.info(("Saving results..."))
            save_annotated_results(results, args.res_path)

            st.info(("Removing tmp folder..."))
            shutil.rmtree(args.tmp_path)

            st.success("All done. Displaying result gallery...")
            display_gallery(left_images=pils, right_images=results)

if __name__ == "__main__":
    main()
