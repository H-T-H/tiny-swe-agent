import json

from model import Model
from config import model_config
from env import TOOL_TIMEOUT_PREFIX, run_command
from prompt import SYSTEM_TEMPLATE, INSTANCE_TEMPLATE

class agent():
    def __init__(self):
        self.model = Model(model_config)
        self.messages: list = []
        self.end = False

    def run(self, issue:str):
        self.end = False
        self.messages.append({"role": "system", "content": SYSTEM_TEMPLATE})
        self.messages.append({"role": "user", "content": INSTANCE_TEMPLATE.replace("<<TASK>>", issue)})
        while not self.end:
            self.step()
            
    def continue_run(self, issue:str):
        self.end = False
        self.messages.append({"role": "user", "content": issue})
        while not self.end:
            self.step()

    def step(self):
        """Query the LM, execute actions."""
        output = self.model.query(self.messages)
        self.messages += output
        self.print_output(output)
        self.execute_actions(output)

    def execute_actions(self, output):
        for item in output:
            if item.type == "function_call":
                if item.name == "bash":
                    arguments = json.loads(item.arguments)
                    command = str(arguments.get("command", "")).strip()
                    if not command:
                        continue
                    tool_output = run_command(command)
                    if tool_output.startswith(TOOL_TIMEOUT_PREFIX):
                        output_for_model = (
                            f"{tool_output}\n"
                            "The bash tool timed out. You should split the task into smaller commands or increase timeout."
                        )
                    else:
                        output_for_model = tool_output if tool_output.strip() else "[command completed with no stdout]"
                    self.messages.append({
                    "type": "function_call_output",
                    "call_id": item.call_id,
                    "output": output_for_model,
                })
                    if tool_output.strip() == "COMPLETE_TASK":
                        self.end = True

    def print_output(self, output):
        for item in output:
            if getattr(item, "type", None) != "message":
                continue
            for content in getattr(item, "content", []) or []:
                if getattr(content, "type", None) == "output_text":
                    text = getattr(content, "text", "")
                    if text:
                        print(f"[agent] assistant: {text}")
