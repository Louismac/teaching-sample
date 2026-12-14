# ----------------------------------------------------------------------
# Week 3 · Exercise 04 · MODIFY    Concept: dot.music.amplitude() and a threshold
# ----------------------------------------------------------------------
# PREDICT  The circle should appear every time the cat meows. The
#          threshold is 1.0. Do you think the amplitude ever gets that
#          big?
# RUN      python week3/exercises/ex04_cat_detector.py
# TASK     (1) Uncomment the print() line, run it and watch the numbers.
#          (2) Set threshold to a value that is bigger than the quiet
#          parts but smaller than the meows.
# HINT     Amplitude numbers are usually tiny, like 0.003. Look at what
#          gets printed during a meow compared with the silence.
# CHECK    The circle flashes on with each meow and disappears in
#          between.
# ----------------------------------------------------------------------

from dorothy import Dorothy

dot = Dorothy(640, 480)

class MySketch:

    def __init__(self):
        dot.start_loop(self.setup, self.draw)

    def setup(self):
        dot.music.start_file_stream("week3/audio/meow.wav")
        self.threshold = 0.1

    def draw(self):
        dot.background(dot.white)
        amp = dot.music.amplitude()
        print(amp)
        if amp > self.threshold:
            dot.fill(dot.orange)
            dot.circle((dot.width // 2, dot.height // 2), 150)

MySketch()
