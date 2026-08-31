from apex.core.assistant import ApexAssistant


def main() -> None:
    assistant = ApexAssistant()

    print("Apex is starting...")
    print("Type 'exit' to quit.\n")

    while True:
        text = input("You: ").strip()

        if text.lower() == "exit":
            print("Apex: Goodbye!")
            break

        result = assistant.process(text)

        print(f"Apex: {result.message}")


if __name__ == "__main__":
    main()