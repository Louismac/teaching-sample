# ----------------------------------------------------------------------
# Week 3 · Exercise 05 · FIX       Concept: self. variables remember between frames
# ----------------------------------------------------------------------
# PREDICT  self.index goes up by 1 every frame. So why does the dot never
#          move? Look at where self.index is set to 0.
# RUN      python week3/exercises/ex05_stuck_at_zero.py
# TASK     The dot is stuck on the first point. Move ONE line so the dot
#          steps around the face.
# HINT     setup() runs once. draw() runs every frame. If you set
#          something to 0 inside draw(), it goes back to 0 every frame.
# CHECK    A dot travels around the face, leaving a fading trail.
# ----------------------------------------------------------------------

from dorothy import Dorothy

dot = Dorothy(640, 480)

class MySketch:

    def __init__(self):
        dot.fps = 10
        dot.start_loop(self.setup, self.draw)

    def setup(self):
        self.face = [
            (450, 300), (437, 361), (400, 411), (346, 442), (284, 449), (225, 429),
            (178, 388), (153, 331), (153, 268), (178, 211), (224, 170), (284, 150),
            (346, 157), (400, 188), (437, 238), (270, 250), (256, 269), (233, 261),
            (233, 238), (256, 230), (370, 250), (356, 269), (333, 261), (333, 238),
            (356, 230), (356, 376), (330, 393), (300, 400), (269, 393), (243, 376)
        ]

    def draw(self):
        self.index = 0
        dot.background((255, 0, 255, 10))
        if self.index >= len(self.face):
            self.index = 0
        dot.fill(dot.white)
        dot.circle(self.face[self.index], 10)
        self.index = self.index + 1

MySketch()
