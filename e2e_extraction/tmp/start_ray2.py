import subprocess
import time
import socket
import ray
import torch
import os
import socket
from ray.util.placement_group import placement_group

# Configuration
MODEL_NAME = "/p/scratch/westai0039/dny/pdf-content_extraction/e2e_extraction/models/deepseek_r1"  # Change to any Hugging Face model
NUM_NODES = 4  # Adjust based on available nodes
GPUS_PER_NODE = 4  # Adjust based on available GPUs per node
PORT = 8000  # Port for OpenAI API compatibility
HEAD_NODE_IP = "10.11.185.140"  # Will be dynamically determined
HEAD_CHECK_INTERVAL = 5  # Seconds between checks for the Head Node
MAX_WAIT_TIME = 60  # Max time (seconds) a Worker Node waits for the Head Node to start


def get_local_ip() -> str:
    """Get the IP address of this node."""

    hostname = socket.gethostname()
    local_ip = socket.gethostbyname(hostname)

    return local_ip


def is_head_node() -> bool:
    """Check if this node is the Ray Head Node."""

    global HEAD_NODE_IP

    if socket.gethostname() == "jrc0910":

        ip = get_local_ip()
        print(f"head ip: {ip}")
        HEAD_NODE_IP = ip

        return True
    else:
        return False


def wait_for_head_node():
    """Worker nodes wait until the Head Node is fully operational."""

    elapsed_time = 0
    while elapsed_time < MAX_WAIT_TIME:

        if HEAD_NODE_IP:
            print(f"Head Node detected at {HEAD_NODE_IP}. Attempting to join...")
            return

        print(f"Waiting for Head Node... ({elapsed_time}s elapsed)")
        time.sleep(HEAD_CHECK_INTERVAL)
        elapsed_time += HEAD_CHECK_INTERVAL

    print("Timeout: No Head Node found. Exiting.")
    exit(1)


def start_ray():
    """Start Ray cluster on Head or Worker Node with enforced order."""

    ray.shutdown()
    time.sleep(10)
    ray.init()

    pg = placement_group([{"CPU": 8, "GPU": 4}])  # Define the placement group
    ray.get(pg.ready())  # Wait for it to be scheduled
    print(ray.util.placement_group_table())

    if is_head_node():

        local_ip = get_local_ip()
        print(f"Starting Ray Head Node on {local_ip}:6379...")

        subprocess.run(
            f"ray start --head --port=6379 --node-ip-address={local_ip}", shell=True
        )

        print(f"Head Node started: {socket.gethostname()}")

    else:
        wait_for_head_node()  # Ensure the Head Node is running before joining
        print(f"Joining Ray cluster at {HEAD_NODE_IP}:6379...")
        subprocess.run(f"ray start --address={HEAD_NODE_IP}:6379", shell=True)
        print(f"Worker Node joined the cluster: {socket.gethostname()}")
        pg = placement_group([{"CPU": 1, "GPU": 4}])
        ray.get(pg.ready())


def start_vllm_api():
    """Start vLLM with OpenAI API on Head Node only."""

    if not is_head_node():
        print("This is a Worker Node. No vLLM deployment.")
        return

    available_gpus = torch.cuda.device_count()
    print(f"Available GPUs on this node: {available_gpus}")

    cmd = (
        f"python3 -m vllm.entrypoints.openai.api_server "
        f"--model {MODEL_NAME} "
        f"--dtype bfloat16 "
        f"--trust-remote-code "
        f"--tensor-parallel-size 4 "
        f"--pipeline-parallel-size {NUM_NODES} "
        f"--port {PORT} "
        f"--max-model-len 4086 "
        f"--gpu_memory_utilization=0.95 "
        f"--distributed-executor-backend ray "
        f"--enforce-eager"
    )

    print(f"Starting vLLM OpenAI API server on port {PORT}...")
    process = subprocess.Popen(cmd, shell=True)


if __name__ == "__main__":
    os.putenv("VLLM_HOST_IP", get_local_ip())
    print(f"PATH: {os.environ.get('VLLM_HOST_IP')}")

    start_ray()

    time.sleep(60)

    if is_head_node():
        # ray status
        start_vllm_api()
