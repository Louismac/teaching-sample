# week3-bounce.py
# An if can change the state: bounce
# Run from the top folder:  python week3/week3-bounce.py     Quit: q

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
        self.speed = 5

    def draw(self):
        dot.paste(sea, (0, 0))
        dot.paste(fox, (self.x, 240))
        self.x = self.x + self.speed

        # at the right edge, turn round
        if self.x > dot.width - 162:
            self.speed = -self.speed
        # at the left edge, turn round
        if self.x < 0:
            self.speed = -self.speed

MySketch()
