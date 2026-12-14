# week3-cut.py
# The first cut
# Run from the top folder:  python week3/week3-cut.py     Quit: q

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
        dot.paste(calm, (0, 0))

        # for the first 3 seconds,
        # cover it with the storm
        if dot.millis < 3000:
            dot.paste(storm, (0, 0))

MySketch()
