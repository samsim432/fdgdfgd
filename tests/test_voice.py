from apex.voice.service import VoiceService


def main() -> None:
    voice = VoiceService()

    print("\n🎙️ Apex voice test")
    print("Say: 'Hello Apex, this is a voice test.'\n")

    text = voice.listen_once(
        duration=5,
        output_path="voice_test.wav",
    )

    print("\n📝 Apex heard:")
    print(text)


if __name__ == "__main__":
    main()