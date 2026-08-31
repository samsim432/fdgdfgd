from apex.voice.listener import MicrophoneListener


def main() -> None:
    listener = MicrophoneListener()

    print("\nSpeak this exact sentence:")
    print('"This is a microphone test for Apex."')
    print()

    recording = listener.record(
        duration=5,
        output_path="test_recording.wav",
    )

    print(f"\nRecording saved to: {recording}")


if __name__ == "__main__":
    main()