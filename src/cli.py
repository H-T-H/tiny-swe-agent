from agent import agent


def main() -> None:
    a = agent()

    issue = input("[cli] Enter your task: ").strip()
    while not issue:
        issue = input("[cli] Task cannot be empty. Enter your task: ").strip()

    a.run(issue)

    while True:
        user_input = input("[cli] Enter your next instruction (type exit to quit): ").strip()
        if user_input.lower() == "exit":
            print("[cli] Exiting.")
            break
        if not user_input:
            print("[cli] Input cannot be empty.")
            continue
        a.continue_run(user_input)


if __name__ == "__main__":
    main()
