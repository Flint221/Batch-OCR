#!/usr/bin/env python3
"""
Batch OCR: extract text from all images in a folder and write to a single output file.

Requires:
    pip install pytesseract pillow
    Tesseract must be installed: https://github.com/UB-Mannheim/tesseract/wiki
"""

import sys
import os
from pathlib import Path
import pytesseract
from PIL import Image

# -----------------------------------------------------------------------
# STEP 1: Set the folder that contains your images (use r"..." on Windows)
INPUT_DIR = r"C:\Users\Mihir\OneDrive\Desktop\Video transcribe test\Images"

# STEP 2: Set where you want the output text file to be saved
OUTPUT_FILE = r"C:\Users\Mihir\OneDrive\Desktop\Video transcribe test\Images\output.txt"
# -----------------------------------------------------------------------

SUPPORTED_EXTENSIONS = {".png", ".jpg", ".jpeg", ".tiff", ".tif", ".bmp", ".gif", ".webp"}


def extract_text(image_path: Path) -> str:
    img = Image.open(image_path)
    return pytesseract.image_to_string(img)


def batch_ocr(input_dir: str, output_file: str) -> None:
    input_path = Path(input_dir)
    if not input_path.is_dir():
        print(f"Error: '{input_dir}' is not a valid directory.", file=sys.stderr)
        sys.exit(1)

    images = sorted(
        p for p in input_path.iterdir()
        if p.is_file() and p.suffix.lower() in SUPPORTED_EXTENSIONS
    )

    if not images:
        print(f"No supported image files found in '{input_dir}'.", file=sys.stderr)
        sys.exit(1)

    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as out:
        for image in images:
            print(f"Processing: {image.name}")
            text = extract_text(image)
            out.write(f"=== {image.name} ===\n")
            out.write(text.strip())
            out.write("\n\n")

    print(f"\nDone. Output written to: {output_path}")


if __name__ == "__main__":
    batch_ocr(INPUT_DIR, OUTPUT_FILE)
