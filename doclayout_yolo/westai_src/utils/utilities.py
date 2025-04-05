import os
from PIL import Image
from typing import List, NoReturn
from pdf2image import convert_from_path
import cv2

def PIL_from_jpgs_tmp_folder(tmp_path: str) -> List[Image.Image]:
    """Reads all JPG images in the 'tmp' folder and returns them as a list of PIL Image objects.

    Args:
        tmp_path: path to tmp folder
    
    Returns:
        List[Image.Image]: parsed PIL images
    """

    output_folder: str = tmp_path
    image_list: List[Image.Image] = []

    if not os.path.exists(output_folder):
        print(f"Folder '{output_folder}' does not exist.")
        return image_list

    # Iterate over all JPG files in the folder
    for file_name in sorted(os.listdir(output_folder)):
        if file_name.lower().endswith(".jpg"):
            image_path: str = os.path.join(output_folder, file_name)
            try:
                img = Image.open(image_path)
                image_list.append(img)
            except Exception as e:
                print(f"Error loading {file_name}: {e}")

    return image_list

def pdf_to_jpgs_tmp_folder(pdf_path: str, tmp_path: str) -> NoReturn:
    """Converts a PDF file into JPG images and saves them in a 'tmp' folder.

    Args:
        pdf_path (str): path to pdf file
        tmp_path (str): path to tmp folder
    """

    output_folder: str = tmp_path
    os.makedirs(output_folder, exist_ok=True)

    try:
        # Convert PDF to images
        images = convert_from_path(pdf_path)

        # Save each page as a JPG file
        for i, image in enumerate(images):
            image_path: str = os.path.join(output_folder, f"page_{i+1}.jpg")
            image.save(image_path, "JPEG")

    except Exception as e:
        print(f"Error: {e}")

def save_annotated_results(images: List[Image.Image], output_path: str) -> NoReturn:
    """Saves a list of PIL images to output path as .jpg

    Args:
        images (List[Image.Image]): images to save
        output_path (str): path to save to
    """    

    os.makedirs(output_path, exist_ok=True)

    try:
        for i, image in enumerate(images):
            image_path: str = os.path.join(output_path, f"page_{i+1}_res.jpg")
            cv2.imwrite(image_path, image)

    except Exception as e:
        print(f"Error: {e}")
