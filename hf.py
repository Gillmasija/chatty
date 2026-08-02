import config
from huggingface_hub import InferenceClient

TEXT_MODELS = getattr(
    config,
    "HF_MODELS",
    ["meta-llama/Llama-3.1-8B-Instruct"],
)

IMAGE_MODEL = getattr(
    config,
    "HF_IMAGE_MODEL",
    "black-forest-labs/FLUX.1-schnell",
)

def generate_response(prompt: str, temperature: float = 0.3, max_tokens: int = 512) -> str:
    key = getattr(config, "HF_API_KEY", None)
    if not key:
        return "Error: HF_API_KEY missing in config.py"
    if not prompt.strip():
        return "Error: Prompt cannot be empty."

    last_error = None

    for model in TEXT_MODELS:
        try:
            client = InferenceClient(model=model, token=key)
            response = client.chat_completion(
                messages=[
                    {
                        "role": "user",
                        "content": prompt,
                    }
                ],
                temperature=temperature,
                max_tokens=max_tokens,
            )

            content = response.choices[0].message.content

            if content:
                return content.strip()

        except Exception as error:
            last_error = error

    return (
        "Hugging Face text model failed.\n"
        f"Tried models: {TEXT_MODELS}\n"
        f"Details: {type(last_error).__name__}: {last_error}"
    )

def generate_image(prompt: str):
    key = getattr(config, "HF_API_KEY", None)

    if not key:
        raise ValueError("HF_API_KEY missing in config.py")

    if not prompt.strip():
        raise ValueError("Image prompt cannot be empty.")

    client = InferenceClient(
        provider="auto",
        api_key=key,
    )

    return client.text_to_image(
        prompt=prompt,
        model=IMAGE_MODEL,
    )