from google import genai


def call_gemini_2_0_flash(questions: list[str], modality: str, args):
    assert modality == "image"

    llm = genai.Client(api_key=args.gemini_apikey)
    prompts = questions
    stop_token_ids = None

    return llm, prompts, stop_token_ids
