# week3-flash.py
# A condition on the frame count
# Run from the top folder:  python week3/week3-flash.py     Quit: q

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

        # 4 frames in every 90: lightning
        if dot.frames % 90 < 4:
            dot.invert(bake=True)

MySketch()
