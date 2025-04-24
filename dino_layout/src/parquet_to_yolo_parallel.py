import io
import os
import tqdm
import pandas as pd
from PIL import Image
import multiprocessing
from multiprocessing import Pool

pq_path = None
out_path = None
n_workers = multiprocessing.cpu_count()


def process_parquet(parquet_filename_and_paths):

    parquet, parquet_path, save_path = parquet_filename_and_paths
    df = pd.read_parquet(os.path.join(parquet_path, parquet))

    image_lines = []

    for _, row in df.iterrows():

        filename = row["filename"]
        image_data = row["image_data"]
        anno_string = row["anno_string"]
        image = Image.open(io.BytesIO(image_data))

        # Save image
        image_path = os.path.join(save_path, "images", filename)
        image.save(image_path)

        # Save annotation
        label_path = os.path.join(
            save_path, "labels", filename.replace(".jpg", ".txt")
        )
        with open(label_path, "w") as f:
            for line in anno_string:
                f.write(line)

        image_lines.append(os.path.join("images", filename) + "\n")

    return image_lines


def parquet2yolo(
    parquet_path: str, output_path: str, num_workers: int
) -> None:

    parquet_list = [f for f in os.listdir(parquet_path) if "parquet" in f]
    save_path = output_path

    if not os.path.exists(save_path):

        os.makedirs(save_path)
        os.makedirs(os.path.join(save_path, "images"))
        os.makedirs(os.path.join(save_path, "labels"))

    with Pool(num_workers) as pool:
        input_args = [(p, parquet_path, save_path) for p in parquet_list]
        results = list(
            tqdm.tqdm(
                pool.imap(process_parquet, input_args), total=len(parquet_list)
            )
        )

    # Flatten and save training list
    with open(os.path.join(save_path, "train300k.txt"), "w") as train_txt:
        for lines in results:
            train_txt.writelines(lines)

    # Create dummy val.txt
    with open(os.path.join(save_path, "train300k.txt"), "r") as f:
        image_list = f.readlines()[:1000]

    with open(os.path.join(save_path, "val.txt"), "w") as val:
        val.writelines(image_list)


# Run
assert pq_path and out_path
parquet2yolo(pq_path, out_path, n_workers)
