import subprocess
import socket
import time

# Configuration
PORT = 6379  # Ray cluster port
HEAD_CHECK_INTERVAL = 2  # Seconds between checks
MAX_WAIT_TIME = 30  # Max wait time to find Head Node


def get_local_ip():
    """Gets the local machine's IP address (assumes eth0/wlan0 as primary interface)."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.settimeout(0)
    try:
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
    except Exception:
        ip = "127.0.0.1"
    finally:
        s.close()
    return ip


def is_head_node_running():
    """Checks if a Head Node is already running on the network."""
    try:
        output = subprocess.check_output(
            ["ray", "status"], stderr=subprocess.DEVNULL, text=True
        )
        if "Cluster resources" in output:
            return True
    except subprocess.CalledProcessError:
        return False
    return False


def find_head_node():
    """Tries to find the Head Node by scanning local IP range."""
    my_ip = get_local_ip()
    subnet = ".".join(my_ip.split(".")[:3])  # Assumes a /24 network (192.168.1.x)

    for i in range(1, 255):
        ip = f"{subnet}.{i}"
        if ip == my_ip:
            continue  # Skip self
        try:
            output = subprocess.check_output(
                ["ray", "status", "--address", f"{ip}:{PORT}"],
                stderr=subprocess.DEVNULL,
                text=True,
            )
            if "Cluster resources" in output:
                return ip
        except subprocess.CalledProcessError:
            pass
    return None


def start_head_node():
    """Starts the Head Node."""
    local_ip = get_local_ip()
    cmd = f"ray start --head --port={PORT} --node-ip-address={local_ip}"
    print(f"Starting Ray Head Node on {local_ip}:{PORT}...")
    subprocess.run(cmd, shell=True)
    print("Head Node started!")


def start_worker_node(head_ip):
    """Starts a Worker Node and connects to the Head Node."""
    cmd = f"ray start --address={head_ip}:{PORT}"
    print(f"Starting Worker Node and connecting to Head Node at {head_ip}:{PORT}...")
    subprocess.run(cmd, shell=True)
    print("Worker Node started!")


def main():
    print("Checking if Head Node is running...")

    # First, check if we're already a Head Node
    if is_head_node_running():
        print("This machine is already a Head Node.")
        return

    # Try to find an existing Head Node
    elapsed_time = 0
    head_ip = None
    while elapsed_time < MAX_WAIT_TIME:
        head_ip = find_head_node()
        if head_ip:
            print(f"Found Head Node at {head_ip}")
            break
        time.sleep(HEAD_CHECK_INTERVAL)
        elapsed_time += HEAD_CHECK_INTERVAL

    if head_ip:
        start_worker_node(head_ip)
    else:
        print("No Head Node found. Starting this machine as the Head Node.")
        start_head_node()


if __name__ == "__main__":
    main()
