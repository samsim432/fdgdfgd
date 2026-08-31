import subprocess


def get_volume() -> str:
    result = subprocess.run(
        [
            "osascript",
            "-e",
            "output volume of (get volume settings)",
        ],
        capture_output=True,
        text=True,
        check=True,
    )

    return result.stdout.strip()


def set_volume(level: int) -> str:
    level = max(0, min(100, int(level)))

    subprocess.run(
        [
            "osascript",
            "-e",
            f"set volume output volume {level}",
        ],
        check=True,
    )

    return f"Volume set to {level} percent."


def mute_volume() -> str:
    subprocess.run(
        [
            "osascript",
            "-e",
            "set volume output muted true",
        ],
        check=True,
    )

    return "Volume muted."


def unmute_volume() -> str:
    subprocess.run(
        [
            "osascript",
            "-e",
            "set volume output muted false",
        ],
        check=True,
    )

    return "Volume unmuted."
