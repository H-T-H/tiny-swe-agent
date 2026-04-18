from openai import APITimeoutError, OpenAI
from tools import BASH_TOOL

class Model:
    def __init__(self, config: dict):
        self.config = config
        api_key = self.config["api_key"]
        base_url = self.config.get("base_url")

        if base_url:
            self.client = OpenAI(api_key=api_key, base_url=base_url)
        else:
            self.client = OpenAI(api_key=api_key)

    def query(self, messages: list[dict], **kwargs):
        timeout = kwargs.get("timeout", self.config.get("timeout", 30))
        attempt = 0
        while True:
            attempt += 1
            try:
                response = self.client.responses.create(
                    model=self.config["model_name"],
                    input=messages,
                    tools=[BASH_TOOL],
                    tool_choice="auto",
                    timeout=timeout,
                )
                return response.output
            except APITimeoutError:
                print(f"[model] request timed out (attempt {attempt}), retrying...")
