from doclayout_yolo import YOLOv10
from PIL import Image
from typing import List
import torch
from multiprocessing import Pool, cpu_count
from tqdm import tqdm
from functools import partial
from utils import flatten_recursive
import os
from tqdm import tqdm


class YoloCustomInference:

    def __init__(
        self,
        model_path: str,
        confidence: float = 0.2,
        device: str = None,
        image_size: int = 1024,
        line_width: int = 5,
        font_size: int = 20,
        font: str = "Arial.ttf",
        plot_labels: bool = True,
        plot_probs: bool = True,
        plot_conf: bool = True,
        batch_size: int = 1,
        max_workers: int = None,
        save_folder_extension: str = "yolo_output",
        save_format: str = ".jpg",
        class_filter: list = None,
        enumeration_tags: bool = False,
    ):
        """YoloCustomInference object.

        Args:
            model_path: path to model
            confidence: detection confidence threshold. Defaults to 0.2.
            device: inference device. Defaults to None.
            image_size: image size. Defaults to 1024.
            line_width: line widht for annotation. Defaults to 5.
            font_size: font size for annotation. Defaults to 20.
            font:
            plot_labels:
            plot_probs:
            plot_conf
            batch_size: for inference. Defaults to 1 (serial).
            max_workers: for saving results. Defaults to inf.
            save_folder_extension: for saving results, target folder extension.
            save_format: for saving results, image data format.
            class_filter: only plot classes given as names in this list
            enumeration_tags: enumerate each box invidiually for plotting
        """

        self.device = device
        if not self.device:
            self.device = (
                "cuda"
                if torch.cuda.is_available()
                else "mps" if torch.backends.mps.is_available() else "cpu"
            )

        self.model = YOLOv10(model_path, verbose=False)
        self.confidence = confidence
        self.img_size = image_size
        self.line_width = line_width
        self.font_size = font_size
        self.font = font
        self.plot_labels = plot_labels
        self.plot_probs = plot_probs
        self.plot_conf = plot_conf
        self.batch_size = batch_size
        self.max_workers = max_workers
        self.save_folder_extension = save_folder_extension
        self.save_format = save_format
        self.plot_filter_classes = class_filter
        self.plot_enumeration_tags = enumeration_tags  # enables subplot saving

    def worker_wrapper(
        self,
        detections: List[Image.Image],
    ) -> None:
        """
        Wrapper for parallel processing.
        """
        for det in detections:

            path_no_ext = os.path.splitext(det.path)[0]
            parent_folder = os.path.dirname(path_no_ext)
            file_name = os.path.splitext(os.path.basename(det.path))[0]
            result_folder = os.path.join(parent_folder, self.save_folder_extension)
            result_filename = os.path.join(result_folder, file_name + self.save_format)

            os.makedirs(result_folder, exist_ok=True)

            det.plot_ext(
                pil=True,
                save=True,
                filename=result_filename,
                line_width=self.line_width,
                font_size=self.font_size,
                font=self.font,
                labels=self.plot_labels,
                probs=self.plot_probs,
                conf=self.plot_conf,
                class_filter=self.plot_filter_classes,
                enumeration_tags=self.plot_enumeration_tags,
            )

    def predict_images(
        self,
        input_images: List[Image.Image],
    ) -> List[Image.Image]:
        """Model inference for each input image separately.

        Args:
            input_images: images o progress
            batch_size: number of images to process in batch
            save_pars: parameters for saving results directly after inference

        Returns:
            List[Image.image]: annotated detection results
        """

        if not input_images:
            return []

        detection_results = []

        # Create batches
        if self.batch_size > 1:
            batched_input_images = [
                input_images[i : i + self.batch_size]
                for i in range(0, len(input_images), self.batch_size)
            ]
        else:
            batched_input_images = input_images

        # Predict
        for img_batch in tqdm(
            batched_input_images,
            total=len(batched_input_images),
            desc="👁️  Analysing layouts",
        ):

            detection_results.append(
                self.model.predict(
                    img_batch,
                    imgsz=self.img_size,
                    conf=self.confidence,
                    device=self.device,
                    verbose=False,
                )
            )

        return detection_results

    def save_results(
        self,
        results: list,
    ):
        """Save results plots as images.

        Args:
            results: Detection results.
        """
        if not results or len(results) == 0:
            return

        results = flatten_recursive(results)

        max_workers = self.max_workers

        if max_workers is None:
            max_workers = max(cpu_count() - 1, 1)

        # Wrap extra args with functools.partial to create a pickleable function
        func = partial(self.worker_wrapper)

        if max_workers == 1:
            for _ in tqdm(
                map(func, results),
                total=len(results),
                desc="📥  Saving detection results",
            ):
                pass
        else:
            with Pool(processes=max_workers) as pool:
                for _ in tqdm(
                    pool.imap_unordered(func, results),
                    total=len(results),
                    desc="📥  Saving detection results",
                ):
                    pass
