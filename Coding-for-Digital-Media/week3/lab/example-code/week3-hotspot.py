# week3-hotspot.py
# and: both must be true
# Run from the top folder:  python week3/week3-hotspot.py     Quit: q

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
        dot.paste(storm, (0, 0))
        x = dot.mouse_x
        y = dot.mouse_y

        # a hotspot over the boat
        over_x = x > 250 and x < 450
        over_y = y > 200 and y < 360

        if over_x and over_y:
            dot.paste(calm, (0, 0))

MySketch()
