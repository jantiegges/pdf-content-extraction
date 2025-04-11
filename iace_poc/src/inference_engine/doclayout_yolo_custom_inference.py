from doclayout_yolo import YOLOv10
from PIL import Image
from typing import List
import torch
from tqdm import tqdm
from functools import partial
import os
from tqdm import tqdm


class YoloCustomInference:

    def __init__(
        self,
        model_path: str,
        line_width: int,
        font_size: int,
        confidence: float = 0.2,
        device: str = None,
        image_size: int = 1024,
        font: str = "Arial.ttf",
        plot_labels: bool = True,
        plot_probs: bool = True,
        plot_conf: bool = True,
        batch_size: int = 1,
        save_folder_extension: str = "yolo_output",
        save_format: str = ".jpg",
        class_filter: list = None,
        enumeration_tags: bool = False,
        box_color: tuple = (255, 0, 0),
        txt_color: tuple = (255, 255, 255),
        label_pos: str = "dynamic",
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
            save_folder_extension: for saving results, target folder extension.
            save_format: for saving results, image data format.
            class_filter: only plot classes given as names in this list
            enumeration_tags: enumerate each box invidiually for plotting
            box_color
            txt_color
        """
        if not model_path:
            raise ValueError("No layout detection model given")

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
        self.save_folder_extension = save_folder_extension
        self.save_format = save_format
        self.plot_filter_classes = class_filter
        self.plot_enumeration_tags = enumeration_tags  # enables subplot saving
        self.box_color = box_color
        self.txt_color = txt_color
        self.label_pos = label_pos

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

            det_res = self.model.predict(
                img_batch,
                imgsz=self.img_size,
                conf=self.confidence,
                device=self.device,
                verbose=False,
            )

            for d in det_res:
                detection_results.append(d)

        return detection_results

    def worker_wrapper(
        self,
        detection,
    ) -> None:

        path_no_ext = os.path.splitext(detection.path)[0]
        parent_folder = os.path.dirname(path_no_ext)
        file_name = os.path.splitext(os.path.basename(detection.path))[0]
        result_folder = os.path.join(parent_folder, self.save_folder_extension)
        result_filename = os.path.join(result_folder, file_name + self.save_format)

        os.makedirs(result_folder, exist_ok=True)

        detection.plot_ext(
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
            box_color=self.box_color,  # (255, 0, 0),
            txt_color=self.txt_color,  # (255, 255, 255),
            label_pos=self.label_pos,
            filter_boxes=True,
            filter_boxes_threshold=0.5,
        )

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

        # results = flatten_recursive(results)

        # Wrap extra args with functools.partial to create a pickleable function
        func = partial(self.worker_wrapper)

        for _ in tqdm(
            map(func, results),
            total=len(results),
            desc="📥 Saving detection results",
        ):
            pass
