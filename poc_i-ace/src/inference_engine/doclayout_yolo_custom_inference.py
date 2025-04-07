from doclayout_yolo import YOLOv10
from PIL import Image
from typing import List
import torch


class YoloCustomInference:

    def __init__(
        self,
        model_path: str,
        confidence: float = 0.2,
        device: str = None,
        image_size: int = 1024,
        line_width: int = 5,
        font_size: int = 20,
    ):
        """YoloCustomInference object.

        Args:
            model_path (str): path to model
            confidence (float, optional): detection confidence threshold. Defaults to 0.2.
            device (str, optional): inference device. Defaults to None.
            image_size (int, optional): image size. Defaults to 1024.
            line_width (int, optional): line widht for annotation. Defaults to 5.
            font_size (int, optional): font size for annotation. Defaults to 20.
        """

        self.device = device
        if not self.device:
            self.device = (
                "cuda"
                if torch.cuda.is_available()
                else "mps" if torch.backends.mps.is_available() else "cpu"
            )

        self.model = YOLOv10(model_path)
        self.confidence = confidence
        self.img_size = image_size
        self.line_width = line_width
        self.font_size = font_size

    def predict_images(
        self, input_images: List[Image.Image], batch_size: int, save_pars: dict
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

        # Predict each image
        for img in input_images:

            det_res = self.model.predict(
                img,
                imgsz=self.img_size,
                conf=self.confidence,
                device=self.device,
            )

            # Annotate result
            detection_results.append(
                det_res[0].plot(
                    pil=True, line_width=self.line_width, font_size=self.font_size
                )
            )

        return detection_results
