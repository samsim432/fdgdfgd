from pathlib import Path

import sounddevice as sd
import soundfile as sf


class MicrophoneListener:
    def __init__(
        self,
        sample_rate: int = 16_000,
        channels: int = 1,
    ) -> None:
        self.sample_rate = sample_rate
        self.channels = channels

    def record(
        self,
        duration: float = 5.0,
        output_path: str | Path = "recording.wav",
    ) -> Path:
        output_path = Path(output_path)

        print(f"🎤 Recording for {duration:.1f} seconds...")

        audio = sd.rec(
            int(duration * self.sample_rate),
            samplerate=self.sample_rate,
            channels=self.channels,
            dtype="float32",
        )

        sd.wait()

        sf.write(
            output_path,
            audio,
            self.sample_rate,
        )

        print(f"💾 Recording saved to {output_path}")

        return output_path