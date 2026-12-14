# week3-caption.py
# A layer that appears for a while
# Run from the top folder:  python week3/week3-caption.py     Quit: q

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
        t = dot.millis

        # on screen from 2 to 6 seconds
        if t > 2000 and t < 6000:
            dot.no_stroke()
            dot.fill(dot.black)
            dot.rectangle((0, 400), (640, 480))
            dot.fill(dot.white)
            dot.text("NORTH ATLANTIC", 30, 425, 32)

MySketch()
