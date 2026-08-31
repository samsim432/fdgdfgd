from pathlib import Path
import subprocess

import sounddevice as sd
import soundfile as sf


class TextToSpeech:
    def __init__(
        self,
        model_path: str | Path = "models/voices/en_US-lessac-medium.onnx",
        config_path: str | Path = "models/voices/en_US-lessac-medium.onnx.json",
    ) -> None:
        self.model_path = Path(model_path)
        self.config_path = Path(config_path)

        if not self.model_path.exists():
            raise FileNotFoundError(
                f"Piper model not found: {self.model_path}"
            )

        if not self.config_path.exists():
            raise FileNotFoundError(
                f"Piper config not found: {self.config_path}"
            )

    def speak(
        self,
        text: str,
        output_path: str | Path = "tts_output.wav",
    ) -> Path:
        output_path = Path(output_path)

        process = subprocess.run(
            [
                "piper",
                "-m",
                str(self.model_path),
                "-c",
                str(self.config_path),
                "-f",
                str(output_path),
            ],
            input=text,
            text=True,
            capture_output=True,
            check=True,
        )

        audio, sample_rate = sf.read(output_path)

        sd.play(audio, sample_rate)
        sd.wait()

        return output_path