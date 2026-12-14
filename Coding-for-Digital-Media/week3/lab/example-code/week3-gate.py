# week3-gate.py
# A gate: cut on the volume
# Run from the top folder:  python week3/week3-gate.py     Quit: q

from dorothy import Dorothy
from c4dm import load, load_folder

dot = Dorothy(640, 480)

storm = load("media/ship/frame_01.jpg")
flash = load("media/ship/frame_16.jpg")

class MySketch:

    def __init__(self):
        dot.start_loop(self.setup, self.draw)

    def setup(self):
        dot.music.start_file_stream(
            "week3/audio/drums.wav")

    def draw(self):
        # loud enough? show the lightning
        if dot.music.amplitude() > 0.05:
            dot.paste(flash, (0, 0))
        else:
            dot.paste(storm, (0, 0))

MySketch()
