import os
import argparse
from huggingface_hub import snapshot_download


def download_model_from_hf(
    model_name: str, save_path: str, model_folder: str = None, subpatterns: list = None
):
    """Downloads a model from HuggingFace and saves it locally.

    Args:
        model_name: model name to download
        save_path: path so save model to
        model_folder: (optional) folder to save model to
        subpatterns: (optional) tags for model download
    """
    try:
        if not model_folder:
            model_folder = model_name.split("/")[-1]

        save_path = os.path.join(save_path, model_folder)
        os.makedirs(save_path, exist_ok=True)
        if subpatterns:
            snapshot_download(
                repo_id=model_name, local_dir=save_path, allow_patterns=subpatterns
            )
        else:
            snapshot_download(repo_id=model_name, local_dir=save_path)
        print(f"✅ Model downloaded successfully to {save_path}")

    except Exception as e:
        print(f"❌ Error downloading model: {e}")


def main():
    parser = argparse.ArgumentParser(description="Downloads a model from HuggingFace")
    parser.add_argument("--model-name", default=None, required=True, type=str)
    parser.add_argument("--model-identifier", default=None, required=False, type=str)
    parser.add_argument("--local-model-name", default=None, required=False, type=str)
    parser.add_argument("--save-path", default="./models", required=False, type=str)
    args = parser.parse_args()

    download_model_from_hf(
        model_name=args.model_name,
        save_path=args.save_path,
        model_folder=args.local_model_name,
        subpatterns=args.model_identifier,
    )


if __name__ == "__main__":
    main()
