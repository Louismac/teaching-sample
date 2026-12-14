"""Small helpers for Coding for Digital Media, weeks 1 to 5.

    from c4dm import load, load_folder

load("media/fox.png")       -> one picture
load_folder("media/ship")   -> a list of pictures, in file-name order

In week 8 we open these up: a picture is a numpy array of pixels.
"""
from pathlib import Path
import numpy as np
from PIL import Image


def load(path):
    """Open an image file and return it as an array of pixels."""
    image = Image.open(path)
    if image.mode not in ("L", "RGB", "RGBA"):
        image = image.convert("RGBA")
    return np.array(image)


def load_folder(folder):
    """Open every image in a folder, sorted by file name, as a list."""
    paths = sorted(p for p in Path(folder).iterdir()
                   if p.suffix.lower() in (".jpg", ".jpeg", ".png"))
    return [load(p) for p in paths]
