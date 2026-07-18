import os
import json
from openai import OpenAI
from google import genai
from google.genai import types
from anthropic import Anthropic
from dotenv import load_dotenv

import warnings

warnings.filterwarnings("ignore")

load_dotenv()


def load_config(config_path: str = "config.json") -> dict:
    try:
        with open(config_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        raise FileNotFoundError(f"Config file not found: {config_path} ❌")
    except json.JSONDecodeError:
        raise ValueError(f"Invalid json in the config file: {config_path} ❌")


def get_ai_key(provider):
    key = os.getenv(provider)
    if not key:
        raise ValueError(f"{provider} env variable was not set ❌.")
    return key


CONFIG = load_config()
ACTIVE_PROVIDER = CONFIG["provider"]
PROVIDER_CONFIG = CONFIG[ACTIVE_PROVIDER]


# openAI Function
def run_openai(history: list[dict]) -> str:
    key = get_ai_key("OPENAI_API_KEY")
    client = OpenAI(api_key=key)
    response = client.chat.completions.create(
        model=PROVIDER_CONFIG["model"],
        temperature=PROVIDER_CONFIG["temperature"],
        top_p=PROVIDER_CONFIG["top_p"],
        max_tokens=PROVIDER_CONFIG["max_tokens"],
        messages= history
    )
    return response.choices[0].message.content.strip()


# Gemini Function
def run_gemini(user_message: str) -> str:
    key = get_ai_key("GEMINI_API_KEY")
    client = genai.Client(api_key=key)
    response = client.models.generate_content(
        model=PROVIDER_CONFIG["model"],
        contents=user_message,
        config=types.GenerateContentConfig(
            temperature=PROVIDER_CONFIG["temperature"],
            top_p=PROVIDER_CONFIG["top_p"],
            max_output_tokens=PROVIDER_CONFIG["max_tokens"],
        ),
    )
    return response.text.strip()


# Anthropic Function
def run_anthropic(user_message: str) -> str:
    key = get_ai_key("ANTHROPIC_API_KEY")
    client = Anthropic(api_key=key)
    response = client.messages.create(
        model=PROVIDER_CONFIG["model"],
        max_tokens=PROVIDER_CONFIG["max_tokens"],
        temperature=PROVIDER_CONFIG["temperature"],
        top_p=PROVIDER_CONFIG["top_p"],
        messages=[
            {
                "role": "user",
                "content": user_message,
            }
        ],
    )
    return response.content[0].text


# Router function
def run_llm(history):
    if ACTIVE_PROVIDER == "openai":
        print("History:", history, flush=True)        
        return run_openai(history)
    elif ACTIVE_PROVIDER == "gemini":
        conversation_text = "\n".join(f"{m['role']}: {m['content']}" for m in history)
        return run_gemini(conversation_text)
    elif ACTIVE_PROVIDER == "anthropic":
        conversation_text = "\n".join(f"{m['role']}: {m['content']}" for m in history)
        return run_anthropic(conversation_text)
    else:
        return "[Error] Invalid provider in config.json"
