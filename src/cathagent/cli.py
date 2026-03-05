import argparse

from .agent import CathAgent


def main() -> None:
    parser = argparse.ArgumentParser(prog="cathagent", description="Personal study-life agent")
    parser.add_argument("message", nargs="*", help="Message to send to the agent")
    args = parser.parse_args()

    agent = CathAgent()

    if args.message:
        user_input = " ".join(args.message)
    else:
        user_input = input("You: ")

    reply = agent.handle(user_input)
    print(reply)


if __name__ == "__main__":
    main()

