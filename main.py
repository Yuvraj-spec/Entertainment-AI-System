from agent.agent import run_agent
from tools.formatter import format_output


def main():
    print("\n🎬 Entertainment AI System (Agent Mode)")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("Enter your scene idea: ")

        if user_input.lower() in ["exit", "quit"]:
            print("Exiting...")
            break

        if not user_input.strip():
            print("Please enter a valid prompt.\n")
            continue

        try:
            print("\n⚡ Generating...\n")

            result = run_agent(user_input)
            result = format_output(result)

            print("=== GENERATED SCENE ===\n")
            print(result)
            print("\n" + "-" * 50 + "\n")

        except Exception as e:
            print(f"Error: {str(e)}\n")


if __name__ == "__main__":
    main()