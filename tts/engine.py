import subprocess
import os

# Paths to Piper executable and model
PIPER_EXE = r"C:\Users\HP\OneDrive\Desktop\COder\New folder\piper\piper.exe"
MODEL_PATH = r"C:\Users\HP\OneDrive\Desktop\COder\New folder\piper\en_US-lessac-medium.onnx"

OUTPUT_DIR = "outputs/audio"  # Use your existing folder
os.makedirs(OUTPUT_DIR, exist_ok=True)

def piper_tts(text: str, filename: str) -> str:
    """
    Converts text to speech using Piper TTS.
    Returns the path to the output WAV file.
    """
    output_path = os.path.join(OUTPUT_DIR, filename)

    process = subprocess.run(
        [
            PIPER_EXE,
            "--model", MODEL_PATH,
            "--output_file", output_path
        ],
        input=text,
        text=True,
        capture_output=True
    )

    if process.returncode != 0:
        raise RuntimeError(process.stderr)

    return output_path
