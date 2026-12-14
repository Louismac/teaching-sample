# week3-three-shots.py
# elif: more than two shots
# Run from the top folder:  python week3/week3-three-shots.py     Quit: q

from dorothy import Dorothy
from c4dm import load, load_folder

dot = Dorothy(640, 480)

forest = load("media/forest.jpg")
skyline = load("media/skyline.jpg")
sea = load("media/sea.jpg")

class MySketch:

    def __init__(self):
        dot.start_loop(self.setup, self.draw)

    def setup(self):
        print("setup")

    def draw(self):
        t = dot.millis

        if t < 3000:
            dot.paste(forest, (0, 0))
        elif t < 6000:
            dot.paste(skyline, (0, 0))
        else:
            dot.paste(sea, (0, 0))

MySketch()
