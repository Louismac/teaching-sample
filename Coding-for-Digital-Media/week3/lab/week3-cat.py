from dorothy import Dorothy 

dot = Dorothy() 
class MySketch:
    def __init__(self):
        dot.start_loop(self.setup, self.draw)

    def setup(self):
        dot.music.start_file_stream("week3/audio/meow.wav")
        dot.fill(dot.grey)

    def draw(self):
        dot.background(dot.white)
        #Cat detector!
        if dot.music.amplitude() > 0.01:
            dot.circle((dot.width//2,dot.height//2),200)
        
MySketch() 