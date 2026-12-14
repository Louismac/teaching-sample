# ----------------------------------------------------------------------
# Week 3 · Exercise 03 · FIX       Concept: and / or
# ----------------------------------------------------------------------
# PREDICT  The square should light up only when the mouse is in the TOP
#          LEFT quarter. Look at the word joining the two conditions:
#          will it?
# RUN      python week3/exercises/ex03_top_left_only.py
# TASK     The square lights up in three of the four quarters. Change ONE
#          word so it only lights up in the top left.
# HINT     With 'or', only ONE of the two conditions has to be True.
#          Which word needs BOTH to be True?
# CHECK    The yellow square only appears when the mouse is in the top
#          left quarter.
# ----------------------------------------------------------------------

from dorothy import Dorothy

dot = Dorothy(640, 480)

class MySketch:

    def __init__(self):
        dot.start_loop(self.setup, self.draw)

    def setup(self):
        dot.fill(dot.yellow)

    def draw(self):
        dot.background(dot.black)
        half_w = dot.width // 2
        half_h = dot.height // 2
        if dot.mouse_x < half_w or dot.mouse_y < half_h:
            dot.rectangle((0, 0), (half_w, half_h))

MySketch()
