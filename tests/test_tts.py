from apex.voice.tts import TextToSpeech


def main() -> None:
    tts = TextToSpeech()

    print("🔊 Apex is speaking...")

    tts.speak(
        "Hello, I am Apex. "
        "Your voice assistant is ready."
    )

    print("✅ Speech finished.")


if __name__ == "__main__":
    main()