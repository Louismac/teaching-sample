# ----------------------------------------------------------------------
# Week 3 · Exercise 01 · FIX       Concept: strings and numbers
# ----------------------------------------------------------------------
# PREDICT  Run it. It crashes. Read the LAST line of the error message:
#          what is it complaining about?
# RUN      python week3/exercises/ex01_text_and_numbers.py
# TASK     Fix the crash so the window shows the text "mouse x: 123"
#          (with the real mouse position) as you move.
# HINT     You can't + a string and a number together. str(some_number)
#          turns a number into a string.
# CHECK    The text updates as you move the mouse left and right.
# ----------------------------------------------------------------------

from dorothy import Dorothy

dot = Dorothy(640, 480)

class MySketch:

    def __init__(self):
        dot.start_loop(self.setup, self.draw)

    def setup(self):
        pass

    def draw(self):
        dot.background(dot.black)
        label = "mouse x: " + dot.mouse_x
        dot.text(label, 40, 240, 40)

MySketch()
