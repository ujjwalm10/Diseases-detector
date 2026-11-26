from dotenv import load_dotenv

load_dotenv()

from agent.agent import HealthAgent  # noqa: E402

BANNER = """Health Screening Assistant
Educational only. Not a diagnosis or medical advice.
In an emergency, call your local emergency number.
Type 'exit' to quit, 'reset' to clear the conversation.
"""


def main():
    agent = HealthAgent()
    print(BANNER)
    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not user_input:
            continue
        if user_input.lower() in {"exit", "quit"}:
            break
        if user_input.lower() == "reset":
            agent.reset()
            print("Conversation cleared.\n")
            continue
        print(f"\nAssistant: {agent.run(user_input)}\n")


if __name__ == "__main__":
    main()
