# ----------------------------------------------------------------------
# Week 3 · Exercise 02 · FIX       Concept: if / else and comparisons
# ----------------------------------------------------------------------
# PREDICT  Read the if condition. When will it be True? Will the
#          background ever be blue?
# RUN      python week3/exercises/ex02_left_or_right.py
# TASK     The background should be RED when the mouse is in the left
#          half of the window and BLUE in the right half. Fix the
#          condition.
# HINT     You want to compare the mouse's x position with the halfway
#          point, dot.width // 2.
# CHECK    Move the mouse across the middle line: the colour flips
#          exactly halfway.
# ----------------------------------------------------------------------

from dorothy import Dorothy

dot = Dorothy(640, 480)

class MySketch:

    def __init__(self):
        dot.start_loop(self.setup, self.draw)

    def setup(self):
        pass

    def draw(self):
        if dot.mouse_x > 0:
            dot.background(dot.red)
        else:
            dot.background(dot.blue)

MySketch()
