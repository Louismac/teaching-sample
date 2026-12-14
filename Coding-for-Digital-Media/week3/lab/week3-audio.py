from dorothy import Dorothy

dot = Dorothy() 
class MySketch:
    def __init__(self):
        dot.start_loop(self.setup, self.draw) 

    def setup(self):
        #Check out https://git.arts.ac.uk/lmccallum/samples/ to find some new samples
        dot.music.start_file_stream("week3/audio/test.wav")

    def draw(self):
        dot.background(dot.white)
        r = (10000*dot.music.amplitude())*0.3
        dot.fill(dot.green)
        dot.circle((dot.width//2, dot.height//2), int(r))
               
MySketch() 