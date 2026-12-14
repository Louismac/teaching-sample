# week3-mouse-cut.py
# Let the viewer make the cut
# Run from the top folder:  python week3/week3-mouse-cut.py     Quit: q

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
        # the mouse chooses the shot
        if dot.mouse_x < 320:
            dot.paste(storm, (0, 0))
        else:
            dot.paste(calm, (0, 0))

MySketch()
