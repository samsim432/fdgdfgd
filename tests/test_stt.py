from apex.voice.stt import SpeechToText


def main() -> None:
    stt = SpeechToText()

    text = stt.transcribe("test_recording.wav")

    print("\n📝 Transcription:")
    print(text)


if __name__ == "__main__":
    main()