# week3-sound-state.py
# Sound and state together
# Run from the top folder:  python week3/week3-sound-state.py     Quit: q

from dorothy import Dorothy
from c4dm import load, load_folder

dot = Dorothy(640, 480)

storm = load("media/ship/frame_01.jpg")
flash = load("media/ship/frame_16.jpg")

class MySketch:

    def __init__(self):
        dot.start_loop(self.setup, self.draw)

    def setup(self):
        dot.music.start_file_stream(
            "week3/audio/drums.wav")
        self.flash = 0

    def draw(self):
        dot.paste(storm, (0, 0))

        # a loud moment sets the flash to full
        if dot.music.amplitude() > 0.05:
            self.flash = 1

        # then it fades
        self.flash = self.flash * 0.9
        if self.flash > 0.02:
            dot.paste(flash, (0, 0),
                      alpha=self.flash)

MySketch()
