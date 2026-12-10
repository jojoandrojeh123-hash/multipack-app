import os

from multiapp.secrets import get_nvidia_api_key


TOOL = {
    "id": "ai-integration-status",
    "name": "AI Integration Status",
    "category": "ai-integrations",
    "description": "Check common AI provider credentials without displaying their values.",
}


def run():
    for variable in ("OPENAI_API_KEY", "ANTHROPIC_API_KEY", "GEMINI_API_KEY"):
        state = "configured" if os.environ.get(variable) else "not set"
        print(f"{variable}: {state}")
    nvidia_state = "configured" if get_nvidia_api_key() else "not set"
    print(f"NVIDIA_API_KEY: {nvidia_state}")