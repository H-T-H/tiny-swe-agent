import subprocess
from config import tool_config

TOOL_TIMEOUT_PREFIX = "[TOOL_TIMEOUT]"

def run_command(
    command: str,
    timeout: int = tool_config["timeout"],
    cwd: str | None = None,
) -> str:
    if not isinstance(command, str) or not command.strip():
        raise ValueError("`command` must be a non-empty string")
    print(f"[agent] run command: {command}")
    try:
        result = subprocess.run(
            command,
            shell=True,
            text=True,
            cwd=cwd,
            timeout=timeout,
            encoding="utf-8",
            errors="replace",
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            check=False,
        )
    except subprocess.TimeoutExpired as e:
        timeout_message = f"{TOOL_TIMEOUT_PREFIX} command timed out after {timeout}s: {command}"
        print(f"[agent] {timeout_message}")

        partial_output = e.output.decode("utf-8", errors="replace") if isinstance(e.output, bytes) else (e.output or "")
        if partial_output:
            return f"{timeout_message}\n\n[partial output]\n{partial_output}"
        return timeout_message

    print(f"[agent] command finished with code: {result.returncode}")
    return result.stdout
