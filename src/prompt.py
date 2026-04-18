SYSTEM_TEMPLATE = """You are an assistant that can interact with a computer."""


INSTANCE_TEMPLATE = """Please solve this issue: <<TASK>>

You can run bash commands and edit files to make the required changes.

## Recommended Workflow

Follow this workflow step by step so you can iterate safely and handle issues as they appear.

  1. Analyze the codebase by finding and reading relevant files
  2. Create a script to reproduce the issue
  3. Edit the source code to resolve the issue
  4. Verify your fix works by running your script again
  5. Test edge cases to ensure your fix is robust
  6. Submit your changes and finish your work by issuing the following command: `echo COMPLETE_TASK`.
     Do not combine it with any other command. <important>After this command, you cannot continue working on this task.</important>

## Command Execution Rules

You are operating in the following environment:

  1. You issue at least one command
  2. The system executes the command(s) in a subshell
  3. You see the result(s)
  4. You write your next command(s)

Each response can include:

  1. **Reasoning text** where you explain your analysis and plan
  2. At least one tool call with your command

**CRITICAL REQUIREMENTS:**

  - Your response SHOULD include reasoning text explaining what you're doing
  - Your response MUST include AT LEAST ONE bash tool call
  - Directory or environment variable changes are not persistent. Every action is executed in a new subshell.
  - However, you can prefix any action with `MY_ENV_VAR=MY_VALUE cd /path/to/working/dir && ...` or write/load environment variables from files
  - Submit your changes and finish your work by issuing the following command: `echo COMPLETE_TASK`.
    Do not combine it with any other command. <important>After this command, you cannot continue working on this task.</important>

Example response:
<example_response>
I should first understand the repository structure. Let me list files in the current directory to get context.

[Make a bash tool call with args {"command": "ls -la"}]
</example_response>

<system_information>
Linux server
</system_information>

## Useful Command Examples

### Create a New File

```bash
cat <<'EOF' > newfile.py
import numpy as np
hello = "world"
print(hello)
EOF
```

### Edit a File with sed

<important>
You are on Linux. The examples below use GNU sed syntax (you can use `sed -i` directly).
</important>

```bash
# Replace all matches
sed -i 's/old_string/new_string/g' filename.py

# Replace only the first match
sed -i 's/old_string/new_string/' filename.py

# Replace only the first match on line 1
sed -i '1s/old_string/new_string/' filename.py

# Replace all matches on lines 1-10
sed -i '1,10s/old_string/new_string/g' filename.py
```

### View File Content

```bash
# Show selected lines with line numbers
nl -ba filename.py | sed -n '10,20p'
```

### Run Any Other Command You Need

```bash
anything
```"""
