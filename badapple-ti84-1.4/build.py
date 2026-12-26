
#!/usr/bin/env python3
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
UTIL = ROOT / "util"
BIN = ROOT / "bin"

FRAMES = ROOT / "video" / "frames.bin.gz"
VIDEO_BIN = BIN / "videopages.bin"
CODE_BIN = BIN / "codepages.bin"
COMBINED_BIN = BIN / "badapple.bin"
OUTPUT = ROOT / "badapple.8xk"

def run(command, description):
    print(f"\n{description}...", flush=True)
    subprocess.run(command, cwd=ROOT, check=True)

def main():
    BIN.mkdir(exist_ok=True)

    # Check the input video
    if not FRAMES.is_file():
        raise FileNotFoundError(
            f"Missing video file: {FRAMES}\n"
            "Put frames.bin.gz inside the video folder."
        )

    # Encode the video if it has not already been encoded
    if not VIDEO_BIN.is_file():
        run(
            [sys.executable, str(UTIL / "encode.py"),
             str(FRAMES), str(VIDEO_BIN)],
            "Encoding video"
        )
    else:
        print("Video already encoded; keeping existing videopages.bin.")

    # The assembly includes these four generated music files.
    # Keep existing files so the audio generator does not need to run again.
    tracks = [
        ROOT / "music" / "track1.asm",
        ROOT / "music" / "track2.asm",
        ROOT / "music" / "track3.asm",
        ROOT / "music" / "track4.asm",
    ]

    missing = [p for p in tracks if not p.is_file()]
    if missing:
        raise FileNotFoundError(
            "Missing generated music assembly files:\n"
            + "\n".join(str(p.relative_to(ROOT)) for p in missing)
            + "\nGenerate them with the audio.py command in the instructions."
        )

    # Assemble the calculator program
    spasm = UTIL / "spasm.exe"
    if not spasm.is_file():
        spasm = UTIL / "spasm"

    if not spasm.is_file():
        raise FileNotFoundError("Could not find SPASM in the util folder.")

    run(
        [str(spasm), "badapple.asm", str(CODE_BIN)],
        "Assembling calculator program"
    )

    if not CODE_BIN.is_file():
        raise FileNotFoundError("SPASM did not create codepages.bin.")

    # Join the program and video data
    print("\nJoining code and video...", flush=True)
    with CODE_BIN.open("rb") as code, VIDEO_BIN.open("rb") as video:
        with COMBINED_BIN.open("wb") as output:
            output.write(code.read())
            output.write(video.read())

    # Sign/package the final TI-84 application
    rabbitsign = UTIL / "rabbitsign.exe"
    if not rabbitsign.is_file():
        rabbitsign = UTIL / "rabbitsign"

    if not rabbitsign.is_file():
        raise FileNotFoundError(
            "Could not find rabbitsign.exe in the util folder."
        )

    run(
        [str(rabbitsign), "-f", "-p", "-o", str(OUTPUT),
         str(COMBINED_BIN)],
        "Packaging TI-84 application"
    )

    if not OUTPUT.is_file():
        raise RuntimeError("RabbitSign did not create badapple.8xk.")

    print("\nSUCCESS! Created:", OUTPUT)

if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"\nBUILD FAILED: {error}")
        input("\nPress Enter to close...")
        sys.exit(1)

