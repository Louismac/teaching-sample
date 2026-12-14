from dorothy import Dorothy 
import math

dot = Dorothy() 
class MySketch:
    def __init__(self):
        dot.start_loop(self.setup, self.draw)  

    def setup(self):
        dot.music.start_file_stream("week3/audio/drums.wav")
        dot.music.pause()
        dot.fill(dot.green)

    def draw(self):
        dot.background(dot.white)
        seg = math.floor((dot.mouse_x/dot.width)*5)
        if seg==2:
            dot.rectangle((dot.width//2-100,0),(dot.width//2+100, dot.height))
            dot.music.resume()
        else:
            dot.music.pause()
MySketch() 