import os
from multiprocessing import Pool, cpu_count
from typing import List, Optional
from pdf2image import convert_from_path
from PIL import Image
from tqdm import tqdm
from functools import partial
import hashlib
import uuid


def find_pdfs_in_subfolders(parent_folder: str) -> List[str]:
    """
    Recursively finds all PDFs in each subfolder.
    """
    pdf_paths = []
    for root, _, files in os.walk(parent_folder):
        for file in files:
            if file.lower().endswith(".pdf"):
                full_path = os.path.join(root, file)
                pdf_paths.append(full_path)

    return pdf_paths


def generate_uuid_from_pdf(file_path: str):
    with open(file_path, "rb") as f:
        file_data = f.read()
        file_hash = hashlib.sha256(file_data).hexdigest()

        # Create UUID from hash (first 32 chars of hash as hex)
        return str(uuid.UUID(file_hash[:32]))


def worker_wrapper(
    pdf_path: str, output_folder: str, dpi: int, gen_uuids: bool, max_threads: int
) -> None:
    """
    Wrapper for parallel processing.
    """
    convert_pdf(
        pdf_path,
        output_folder=output_folder,
        dpi=dpi,
        gen_uuids=gen_uuids,
        max_threads=max_threads,
    )


def convert_pdf(
    pdf_path: str,
    output_folder: str,
    dpi: int = 200,
    gen_uuids: bool = False,
    max_threads: int = 1,
) -> None:
    """
    Converts all pages of a single PDF file to images.
    """
    try:
        base_name = os.path.splitext(os.path.basename(pdf_path))[0]

        pdf_output_folder = (
            os.path.join(
                output_folder, base_name + "_" + generate_uuid_from_pdf(pdf_path)
            )
            if gen_uuids
            else os.path.join(output_folder, base_name)
        )

        os.makedirs(pdf_output_folder, exist_ok=True)

        images: List[Image.Image] = convert_from_path(
            pdf_path, dpi=dpi, thread_count=max_threads
        )

        for i, img in enumerate(images):
            img_path = os.path.join(pdf_output_folder, f"page_{i+1}.png")
            img.save(img_path)

    except Exception as e:
        print(f"☠️ Error processing {pdf_path}: {e}")


def convert_multiple_pdfs(
    pdf_paths: List[str],
    output_folder: str = "output_images",
    dpi: int = 200,
    max_workers: Optional[int] = None,
    max_threads: Optional[int] = 1,
    gen_uuids: Optional[bool] = False,
) -> None:
    """
    Parallel conversion of multiple PDF files to images, with a progress bar.
    """
    if max_workers is None:
        max_workers = max(cpu_count() - 1, 1)

    # Wrap extra args with functools.partial to create a pickleable function
    func = partial(
        worker_wrapper,
        output_folder=output_folder,
        dpi=dpi,
        gen_uuids=gen_uuids,
        max_threads=max_threads,
    )

    if max_workers == 1:
        for _ in tqdm(
            map(func, pdf_paths),
            total=len(pdf_paths),
            desc="🛠️  Converting PDFs to imgs",
        ):
            pass

    else:
        with Pool(processes=max_workers) as pool:
            for _ in tqdm(
                pool.imap_unordered(func, pdf_paths),
                total=len(pdf_paths),
                desc="🛠️  Converting PDFs to imgs",
            ):
                pass


# # Example usage:
# import time
# pdf_root_folder = "/home/dny/ws/pdf-content-extraction/poc_i-ace/input"
# img_output_folder = "/home/dny/ws/pdf-content-extraction/poc_i-ace/output"
# pdf_file_paths = find_pdfs_in_subfolders(pdf_root_folder)
# quality = 200

# start = time.time()
# convert_multiple_pdfs(
#     pdf_paths=pdf_file_paths,
#     output_folder=img_output_folder,
#     dpi=quality
#     max_workers=len(pdf_file_paths),
# )
# end = time.time()

# print(f"Execution time: {end - start:.6f} seconds")
