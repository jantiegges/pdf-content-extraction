import os
import shutil
import math
from pdf2image import convert_from_path
from typing import Union
from concurrent.futures import ThreadPoolExecutor


def convert_pdf_to_image_parallel(
    pdf_path: Union[str, list[str]],
    dpi: int = 200,
    fmt: str = "png",
) -> None:
    """Allocates half of available workers for pdf to image conversion.

    Args:
        pdf_path: link to pdf
        dpi (optional): resultion. Defaults to 200.
        fmt (optional): format. Defaults to "png".
    """

    if not isinstance(pdf_path, list):

        # Process single pdf file
        convert_from_path(
            pdf_path,
            dpi=dpi,
            fmt=fmt,
            thread_count=max(1, math.ceil(os.cpu_count() / 2)),
            output_folder=os.path.split(pdf_path)[0],
        )

    else:

        def wrapper_func(pdf_path):
            convert_from_path(
                pdf_path=pdf_path,
                dpi=dpi,
                fmt=fmt,
                thread_count=max(1, math.ceil(os.cpu_count() / 2 / len(pdf_path))),
                output_folder=os.path.split(pdf_path)[0],
            )

        # Process multiple pdf files
        with ThreadPoolExecutor(
            max_workers=max(1, math.ceil(os.cpu_count() / 2))
        ) as executor:
            _ = list(executor.map(wrapper_func, pdf_path))
