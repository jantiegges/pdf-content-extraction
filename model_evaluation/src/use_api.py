import argparse
import requests
import json
from typing import Dict, Any, Optional


def get_models(host_ip: str, port: str = None) -> None:
    """Request models from an OpenAI model API

    Args:
        host_ip: ip of the api service
        port: port of the api service
    """
    if not port:
        url = f"{host_ip}/v1/models"
    else:
        url = f"http://{host_ip}:{port}/v1/models"

    response = requests.get(url)
    print(response.json().get("data", []))


def send_request(
    model_name: str,
    host_ip: str,
    prompt: str,
    max_tokens: int = 50,
    temperature: float = 1.0,
    top_p: float = 1.0,
    port: str = None,
    api_key: str = "None",
) -> Dict[str, Any]:
    """Sends a http request to a OpenAI model API

    Args:
        model_name: model to use
        host_ip: ip of the api service
        port: port of the api service
        prompt: prompt to pass
        max_tokens: number of response tokens before stop. Defaults to 50.
        temperature: controls randomness (lower more determinisitc)
        top_p: nucleus sampling probability mass
        use_premises: load premises from test_api_config.py

    Returns:
        Dict: api response
    """

    if not port:
        url = f"{host_ip}/v1/chat/completions"
    else:
        url = f"http://{host_ip}:{port}/v1/chat/completions"

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}",
    }
    data = {
        "model": model_name,
        "messages": [
            {"role": "user", "content": prompt},
        ],
        "max_tokens": max_tokens,
        "temperature": temperature,
        "top_p": top_p,
    }

    response = requests.post(url, headers=headers, data=json.dumps(data))

    print(json.dumps(response, indent=4))

    return response.json()


def send_vision_text_request(
    model_name: str,
    host_ip: str,
    prompt: str,
    image_path: str = None,
    save_path: str = None,
    max_tokens: int = 50,
    temperature: float = 1.0,
    top_p: float = 1.0,
    api_key: str = "None",
    port: str = None,
) -> Dict[str, Any]:
    """Sends an HTTP request to an OpenAI-compatible API for vision-text models and saves response if needed.

    Args:
        model_name: Model to use.
        host_ip: IP of the API service.
        port: Port of the API service.
        prompt: Text prompt to pass.
        image_path: Path to the image file to be sent (optional).
        save_path: Path to save the API response (optional).
        max_tokens: Number of response tokens before stopping. Defaults to 50.
        temperature: Controls randomness (lower is more deterministic).
        top_p: Nucleus sampling probability mass.

    Returns:
        Dict: API response.
    """
    if not port:
        url = f"{host_ip}/v1/chat/completions"
    else:
        url = f"http://{host_ip}:{port}/v1/chat/completions"

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}",
    }

    messages = [{"role": "user", "content": []}]

    # Append text prompt
    if prompt:
        messages[0]["content"].append({"type": "text", "text": prompt})

    # Append image (if provided)
    if image_path:
        with open(image_path, "rb") as img_file:
            image_data = img_file.read()
        messages[0]["content"].append(
            {
                "type": "image_url",
                "image_url": f"data:image/jpeg;base64,{image_data.encode('base64').decode()}",
            }
        )

    data = {
        "model": model_name,
        "messages": messages,
        "max_tokens": max_tokens,
        "temperature": temperature,
        "top_p": top_p,
    }

    response = requests.post(url, headers=headers, data=json.dumps(data))
    response_json = response.json()

    # Save response if save_path is provided
    if save_path:
        with open(save_path, "w") as file:
            json.dump(response_json, file, indent=4)

    print(json.dumps(response_json, indent=4))

    return response_json


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Sends an exemplary http request to the model API."
    )
    subparsers = parser.add_subparsers(
        dest="mode", required=True, help="Available modes"
    )

    # Post text request
    post_parser = subparsers.add_parser(
        "post", help="Post a http request to the model API"
    )
    post_parser.add_argument("--prompt", default=None, required=True, type=str)
    post_parser.add_argument("--model-name", default=None, required=True, type=str)
    post_parser.add_argument("--host-ip", default=None, required=True, type=str)
    post_parser.add_argument("--port", default=None, required=True, type=str)
    post_parser.add_argument("--max-tokens", default=50, required=False, type=int)
    post_parser.add_argument("--temperature", default=1.0, required=False, type=float)
    post_parser.add_argument("--top-p", default=1.0, required=False, type=float)
    post_parser.add_argument("--api-key", default="None", required=False, type=str)

    # Get request (model list)
    get_parser = subparsers.add_parser("get", help="Get the model list from the API")
    get_parser.add_argument("--host-ip", default=None, required=True, type=str)
    get_parser.add_argument("--port", default=None, required=True, type=str)

    # Post image/text request
    post_img_parser = subparsers.add_parser(
        "postimgtxt", help="Post a http image/text request to the model API"
    )
    post_img_parser.add_argument("--prompt", default=None, required=True, type=str)
    post_img_parser.add_argument("--model-name", default=None, required=True, type=str)
    post_img_parser.add_argument("--host-ip", default=None, required=True, type=str)
    post_img_parser.add_argument("--port", default=None, required=True, type=str)
    post_img_parser.add_argument("--max-tokens", default=50, required=False, type=int)
    post_img_parser.add_argument(
        "--temperature", default=0.4, required=False, type=float
    )
    post_img_parser.add_argument("--top-p", default=0.9, required=False, type=float)
    post_img_parser.add_argument("--api-key", default="None", required=False, type=str)

    args = parser.parse_args()

    if args.mode == "post":

        response = send_request(
            model_name=args.model_name,
            host_ip=args.host_ip,
            port=args.port,
            prompt=args.prompt,
            max_tokens=args.max_tokens,
        )

    elif args.mode == "get":

        get_models(host_ip=args.host_ip, port=args.port)


if __name__ == "__main__":
    main()
