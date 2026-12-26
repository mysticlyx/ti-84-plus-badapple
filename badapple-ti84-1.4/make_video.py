
import cv2
import numpy as np
import gzip
import subprocess
import sys
from pathlib import Path

# Project folders
ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "badapple.mp4"
VIDEO_FOLDER = ROOT / "video"
OUTPUT_GZ = VIDEO_FOLDER / "frames.bin.gz"
OUTPUT_BIN = ROOT / "bin" / "videopages.bin"
ENCODER = ROOT / "util" / "encode.py"

WIDTH = 96
HEIGHT = 64
THRESHOLD = 128

# Check required files
if not INPUT.exists():
    raise FileNotFoundError(
        "badapple.mp4 is missing from the project folder!"
    )

if not ENCODER.exists():
    raise FileNotFoundError(
        "Could not find util/encode.py. "
        "Make sure you downloaded the complete project."
    )

VIDEO_FOLDER.mkdir(exist_ok=True)
OUTPUT_BIN.parent.mkdir(exist_ok=True)

# Open video
cap = cv2.VideoCapture(str(INPUT))

if not cap.isOpened():
    raise RuntimeError("Could not open badapple.mp4")

frame_count = 0

print("STEP 1: Converting MP4 to monochrome frames...")

# Create gzip file
with open(OUTPUT_GZ, "wb") as raw:
    with gzip.GzipFile(fileobj=raw, mode="wb") as gz:

        while True:
            ret, frame = cap.read()

            if not ret:
                break

            # Resize to TI-84 resolution
            frame = cv2.resize(frame, (WIDTH, HEIGHT))

            # Convert to grayscale
            gray = cv2.cvtColor(
                frame, cv2.COLOR_BGR2GRAY
            )

            # Convert to black and white
            binary = (gray >= THRESHOLD).astype(np.uint8)

            # Save frame as 6144 bytes
            gz.write(binary.tobytes())

            frame_count += 1

            if frame_count % 300 == 0:
                print("Processed frames:", frame_count)

cap.release()

if frame_count == 0:
    raise RuntimeError("No frames were converted!")

print("\nSTEP 2: GZIP CREATED")
print("Frames:", frame_count)
print("File:", OUTPUT_GZ)
print("Size:", OUTPUT_GZ.stat().st_size, "bytes")

# STEP 3: Run original TI-84 encoder
print("\nSTEP 3: Encoding videopages.bin...")

# Remove old output so it gets regenerated
OUTPUT_BIN.unlink(missing_ok=True)

subprocess.run(
    [
        sys.executable,
        str(ENCODER),
        str(OUTPUT_GZ),
        str(OUTPUT_BIN)
    ],
    cwd=str(ROOT),
    check=True
)

if not OUTPUT_BIN.exists() or OUTPUT_BIN.stat().st_size == 0:
    raise RuntimeError("videopages.bin was not created!")

print("\nSUCCESS!")
print("Created:", OUTPUT_BIN)
print("Size:", OUTPUT_BIN.stat().st_size, "bytes")
