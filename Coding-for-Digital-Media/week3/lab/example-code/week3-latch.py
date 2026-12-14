# week3-latch.py
# A cut that happens once and stays
# Run from the top folder:  python week3/week3-latch.py     Quit: q

from dorothy import Dorothy
from c4dm import load, load_folder

dot = Dorothy(640, 480)

storm = load("media/ship/frame_01.jpg")
calm = load("media/ship/frame_53.jpg")

class MySketch:

    def __init__(self):
        dot.start_loop(self.setup, self.draw)

    def setup(self):
        self.rescued = False

    def draw(self):
        # has the mouse reached the boat?
        x = dot.mouse_x
        if x > 250 and x < 450:
            self.rescued = True

        if self.rescued:
            dot.paste(calm, (0, 0))
        else:
            dot.paste(storm, (0, 0))

MySketch()
