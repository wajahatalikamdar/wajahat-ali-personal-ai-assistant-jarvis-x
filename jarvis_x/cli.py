from __future__ import annotations

from .brain import JarvisBrain


def main():
    brain = JarvisBrain()
    print("Wajahat Ali's Personal AI Assistant — JARVIS X | type 'help' for commands; 'quit' to exit.")
    while True:
        try:
            text = input("You> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if text.lower() in {"quit", "exit"}:
            break
        print(f"JARVIS> {brain.handle(text)}")


if __name__ == "__main__":
    main()
