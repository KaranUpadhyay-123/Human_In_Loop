import argparse
import asyncio
from ai_agent.knowledge_base import get_answer, add_entry
from ai_agent.help_request import create_help_request

from ai_agent.ai_agent_livekit import run_ai_agent


def run_text_mode():
    print("📞 AI Receptionist (Text Simulation Mode)")
    print("Type 'exit' to end the session.\n")

    while True:
        question = input("Customer: ").strip()
        if question.lower() == "exit":
            print(" Session ended.")
            break

        answer = get_answer(question)

        if answer:
            print(f"AI: {answer}")
        else:
            print("AI: Let me check with my supervisor and get back to you.")
            create_help_request(question)


def run_livekit_mode():
    print("🎧 Starting AI Receptionist (LiveKit Voice Mode)...")
    asyncio.run(run_ai_agent())


def main():
    parser = argparse.ArgumentParser(description="Human-in-the-Loop AI Receptionist")
    parser.add_argument(
        "--mode",
        choices=["text", "livekit"],
        default="text",
        help="Select mode: 'text' for console simulation, 'livekit' for voice mode.",
    )

    args = parser.parse_args()

    if args.mode == "livekit":
        run_livekit_mode()
    else:
        run_text_mode()


if __name__ == "__main__":
    main()
