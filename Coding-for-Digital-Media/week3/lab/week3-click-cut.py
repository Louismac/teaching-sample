# week3-click-cut.py
# Clicks: remember last frame. Each click cuts to the other shot.
# Run from the top folder:  python week3/week3-click-cut.py     Quit: q

from dorothy import Dorothy
from c4dm import load, load_folder

dot = Dorothy(640, 480)

storm = load("media/ship/frame_01.jpg")
calm = load("media/ship/frame_53.jpg")

class MySketch:

    def __init__(self):
        dot.start_loop(self.setup, self.draw)

    def setup(self):
        self.shot = 1
        self.was_pressed = False

    def draw(self):
        # a new click: pressed now, not pressed last frame
        now = dot.mouse_pressed
        if now and not self.was_pressed:
            if self.shot == 1:
                self.shot = 2
            else:
                self.shot = 1
        self.was_pressed = now

        if self.shot == 1:
            dot.paste(storm, (0, 0))
        else:
            dot.paste(calm, (0, 0))

MySketch()
