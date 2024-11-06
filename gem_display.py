from imslib.gfxutil import topleft_label, resize_topleft_label, CLabelRect, CEllipse, CRectangle
from imslib.kivyparticle import ParticleSystem

from kivy.graphics.instructions import InstructionGroup
from kivy.graphics import Color, Ellipse, Line, Rectangle
from kivy.core.window import Window
from kivy.uix.label import Label

from config import time_span, nowbar_h, nowbar_w_margin, beat_marker_len

class GemDisplay(InstructionGroup):
    def __init__(self, time, track, ps=None):
        super(GemDisplay, self).__init__()

        self.time = time # the timestamp (in seconds) of this gem in the song (ie, when does this beat occur?)
        self.track = track
        self.ps = ps

        # color is correlated to lane
        self.color = Color(hsv=(0.5, 1, 1))
        self.ellipse = CEllipse(size=(50, 50))
        
        self.first_hit = False
        self.add(self.color)
        self.add(self.ellipse)

    def time_to_xpos(self, time):
        xpos = self.track.size[0]/time_span * time + self.track.pos[0]
        return xpos
 
    def on_hit(self):
        if not self.first_hit:
            self.remove(self.ellipse)
            self.ps.emitter_x = self.ellipse.cpos[0]
            self.ps.emitter_y = self.ellipse.cpos[1]
            self.ps.start(duration=0.05)
            self.first_hit = True
            return self.first_hit
        return False
    
    def on_pass(self):
        self.color.hsv = (0, 0, 0.5)
        self.hittable = False
    
    def on_resize(self, win_size):
        x = self.time_to_xpos(self.time)
        y = Window.height/2
        self.ellipse.cpos = (x, y)
    
    def on_update(self, now_time):
        x = self.time_to_xpos(self.time - now_time)
        y = self.track.pos[1] + self.track.size[1]/2
        if not self.first_hit:
            self.ellipse.cpos = (x, y)

        if y > Window.height or y < 0:
            return False
        return True