import subprocess
from pathlib import Path

PIPER_EXE = r"C:\Users\HP\OneDrive\Desktop\COder\New folder\piper\piper.exe"
MODEL_PATH = r"C:\Users\HP\OneDrive\Desktop\COder\New folder\piper\en_US-lessac-medium.onnx"
OUTPUT_WAV = "test_output.wav"

text = "Hello, this is a test from Python using Piper text to speech."

process = subprocess.run(
    [
        PIPER_EXE,
        "--model", MODEL_PATH,
        "--output_file", OUTPUT_WAV
    ],
    input=text,
    text=True,
    capture_output=True
)

print("STDOUT:", process.stdout)
print("STDERR:", process.stderr)

if Path(OUTPUT_WAV).exists():
    print("✅ Audio file created:", OUTPUT_WAV)
else:
    print("❌ Audio file not created")
