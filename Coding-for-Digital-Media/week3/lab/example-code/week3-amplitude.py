# week3-amplitude.py
# Amplitude: how loud is it right now?
# Run from the top folder:  python week3/week3-amplitude.py     Quit: q

from dorothy import Dorothy
from c4dm import load, load_folder

dot = Dorothy(640, 480)

sea = load("media/sea.jpg")
fox = load("media/fox.png")

class MySketch:

    def __init__(self):
        dot.start_loop(self.setup, self.draw)

    def setup(self):
        dot.music.start_file_stream(
            "week3/audio/drums.wav")

    def draw(self):
        # a small number, near 0 when quiet
        volume = dot.music.amplitude()

        # louder means bigger
        w = 162 + int(volume * 2000)
        h = 200 + int(volume * 2000)

        dot.paste(sea, (0, 0))
        dot.paste(fox, (200, 100), size=(w, h))

MySketch()
