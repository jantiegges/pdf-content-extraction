from huggingface_hub import snapshot_download
from pathlib import Path

target_folder = Path(__file__).parent.parent / "data" / "docsynth300k-hf"
target_folder.mkdir(exist_ok=True)

# Download DocSynth300K
snapshot_download(
    repo_id="juliozhao/DocSynth300K",
    local_dir=target_folder,
    repo_type="dataset",
)

# snapshot_download(
#     repo_id="juliozhao/DocSynth300K",
#     local_dir=target_folder,
#     repo_type="dataset",
#     resume_download=True,
# )
