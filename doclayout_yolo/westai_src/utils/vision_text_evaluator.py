from google import genai
from google.genai import types
import os

import PIL.Image


def evaluate_images_with_prompt(images, folder_path, api_key, prompt):
    """
    Evaluates a list of PIL images using the Gemini Web API with a custom prompt
    and saves the results to a folder.

    Args:
        images (list): List of PIL Image objects.
        folder_path (str): Path to the folder where results will be saved.
        api_key (str): Your Gemini API key.
        prompt (str): Custom prompt to send with the images.

    Returns:
        None
    """
    # Ensure the output folder exists
    os.makedirs(folder_path, exist_ok=True)

    client = genai.Client(api_key=api_key)

    for img in images:

        response = client.models.generate_content(
            model="gemini-2.0-flash", contents=[prompt, img]
        )

        print(response.text)
