import io
import os
import tqdm
import pandas as pd
from PIL import Image

pq_path = "/p/scratch/westai0039/dny/dino_layout/data/docsynth300k-hf"
out_path = "/p/scratch/westai0039/dny/dino_layout/data/docsynth300k-yolo"


def parquet2yolo(parquet_path: str, output_path: str) -> None:
    """
    Converts a parquet list dataset to YOLO format.

    Parameters
    ----------
    parquet_path
        Path to parquet folder.
    output_path
        Folder to put YOLO-style dataset into.
    """

    parquet_list = os.listdir(parquet_path)
    save_path = output_path

    parquet_list = [f for f in parquet_list if "parquet" in f]

    if not os.path.exists(save_path):
        os.makedirs(save_path)
        os.makedirs(os.path.join(save_path, "images"))
        os.makedirs(os.path.join(save_path, "labels"))

    train_txt = open(os.path.join(save_path, "train300k.txt"), "w")

    for parquet in tqdm.tqdm(parquet_list):

        df = pd.read_parquet(os.path.join("docsynth300k", parquet))

        for _, row in tqdm.tqdm(df.iterrows()):
            filename = row["filename"]
            image_data = row["image_data"]
            anno_string = row["anno_string"]
            image = Image.open(io.BytesIO(image_data))

            # save image / anno / txt
            train_txt.write(os.path.join("images", filename) + "\n")
            image.save(os.path.join(save_path, "images", filename))
            with open(
                os.path.join(
                    save_path, "labels", filename.replace(".jpg", ".txt")
                ),
                "w",
            ) as f:
                for line in anno_string:
                    f.write(line)

    # write validation file (dummy)
    train_txt.close()
    image_list = list(
        open(os.path.join(save_path, "train300k.txt"), "r").readlines()
    )[:1000]
    val = open(os.path.join(save_path, "val.txt"), "w")
    for line in image_list:
        val.write(line)
    val.close()


parquet2yolo(parquet_path=pq_path, output_path=out_path)
