from pathlib import Path

from apex.voice.listener import MicrophoneListener
from apex.voice.stt import SpeechToText
from apex.voice.tts import TextToSpeech


class VoiceService:
    def __init__(self) -> None:
        self.listener = MicrophoneListener()
        self.stt = SpeechToText()
        self.tts = TextToSpeech()

    def listen_once(
        self,
        duration: float = 5.0,
        output_path: str | Path = "recording.wav",
    ) -> str:
        audio_path = self.listener.record(
            duration=duration,
            output_path=output_path,
        )

        text = self.stt.transcribe(audio_path)

        return text

    def speak(self, text: str) -> None:
        self.tts.speak(text)