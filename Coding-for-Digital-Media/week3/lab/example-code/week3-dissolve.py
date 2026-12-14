# week3-dissolve.py
# A dissolve is a cut that takes time
# Run from the top folder:  python week3/week3-dissolve.py     Quit: q

from dorothy import Dorothy
from c4dm import load, load_folder

dot = Dorothy(640, 480)

storm = load("media/ship/frame_01.jpg")
calm = load("media/ship/frame_53.jpg")

class MySketch:

    def __init__(self):
        dot.start_loop(self.setup, self.draw)

    def setup(self):
        self.mix = 0

    def draw(self):
        dot.paste(storm, (0, 0))

        # after 3 seconds, start mixing
        if dot.millis > 3000 and self.mix < 1:
            self.mix = self.mix + 0.01

        if self.mix > 0:
            dot.paste(calm, (0, 0),
                      alpha=self.mix)

MySketch()
