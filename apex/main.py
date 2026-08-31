from apex.core.assistant import ApexAssistant
from apex.system.applications import ApplicationTool
from apex.tools.light import LightTool
from apex.tools.volume import VolumeTool
from apex.voice.service import VoiceService


def build_apex():
    assistant = ApexAssistant()

    # Register Apex tools.
    assistant.register_tool(VolumeTool())
    assistant.register_tool(ApplicationTool())
    assistant.register_tool(LightTool())

    voice = VoiceService()

    return assistant, voice


def main() -> None:
    print("🚀 Starting Apex...\n")

    assistant, voice = build_apex()

    voice.speak(
        "Hello, I am Apex. How can I help you?"
    )

    while True:

        print("\n🎤 Listening...")

        text = voice.listen_once(
            duration=5,
            output_path="recording.wav",
        )

        if not text:
            print("Apex: I didn't hear anything.")
            continue

        print(f"📝 You said: {text}")

        if text.lower().strip() in {
            "exit",
            "quit",
            "goodbye",
        }:
            voice.speak("Goodbye.")
            break

        result = assistant.process(text)

        print(f"🤖 Apex: {result.message}")

        voice.speak(result.message)


if __name__ == "__main__":
    main()
