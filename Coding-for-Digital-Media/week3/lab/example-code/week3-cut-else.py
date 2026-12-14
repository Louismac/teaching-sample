# week3-cut-else.py
# else: what to do otherwise
# Run from the top folder:  python week3/week3-cut-else.py     Quit: q

from dorothy import Dorothy
from c4dm import load, load_folder

dot = Dorothy(640, 480)

storm = load("media/ship/frame_01.jpg")
calm = load("media/ship/frame_53.jpg")

class MySketch:

    def __init__(self):
        dot.start_loop(self.setup, self.draw)

    def setup(self):
        print("setup")

    def draw(self):
        if dot.millis < 3000:
            dot.paste(storm, (0, 0))
        else:
            dot.paste(calm, (0, 0))

MySketch()
