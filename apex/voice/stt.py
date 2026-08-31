from pathlib import Path

from faster_whisper import WhisperModel


class SpeechToText:
    def __init__(
        self,
        model_size: str = "small",
        device: str = "cpu",
        compute_type: str = "int8",
    ) -> None:
        print(f"Loading Whisper model: {model_size}")

        self.model = WhisperModel(
            model_size,
            device=device,
            compute_type=compute_type,
        )

    def transcribe(self, audio_path: str | Path) -> str:
        audio_path = Path(audio_path)

        segments, info = self.model.transcribe(
            str(audio_path),
            beam_size=5,
            language="en",
            vad_filter=True,
            temperature=0,
        )

        text = " ".join(
            segment.text.strip()
            for segment in segments
        ).strip()

        print(f"Detected language: {info.language}")

        return text