# week3-remember.py
# A position the sketch remembers
# Run from the top folder:  python week3/week3-remember.py     Quit: q

from dorothy import Dorothy
from c4dm import load, load_folder

dot = Dorothy(640, 480)

sea = load("media/sea.jpg")
fox = load("media/fox.png")

class MySketch:

    def __init__(self):
        dot.start_loop(self.setup, self.draw)

    def setup(self):
        self.x = 0

    def draw(self):
        dot.paste(sea, (0, 0))
        dot.paste(fox, (self.x, 240))

        self.x = self.x + 3

MySketch()
