import os

model_config = {
    "model_name": "qwen3.6-flash-2026-04-16",
    "api_key": os.getenv("TINY_AGENT_API_KEY", ""),
    "base_url": "",
    "temperature": 0.0,
    "max_tokens": None,
    "timeout": 120,
}

tool_config = {
    "timeout": 60
}
