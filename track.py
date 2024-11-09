from imslib.gfxutil import topleft_label, resize_topleft_label, CLabelRect, CEllipse, CRectangle
from imslib.kivyparticle import ParticleSystem

from kivy.graphics.instructions import InstructionGroup
from kivy.graphics import Color, Ellipse, Line, Rectangle
from kivy.core.window import Window
from kivy.uix.label import Label

from beat_display import BeatDisplay
from gem_display import GemDisplay
from button_display import ButtonDisplay

from config import time_span, nowbar_h, nowbar_w_margin, beat_marker_len

class Track(InstructionGroup):
    def __init__(self, pos, size):
        """
        pos: tuple (x, y) of the lower left corner of the track
        size: tuple (width, height) of the track
        """
        super(Track, self).__init__()
        
        # Track line element
        self.pos = pos
        self.size = size

        self.x_left = pos[0]
        self.x_length = size[0]
        self.x_right = self.x_left + self.x_length

        # Highlight the track boundaries
        self.border_color = Color(hsv=(0, 0, 1))
        self.add(self.border_color)
        self.border = Rectangle(pos=pos, size=size)
        self.add(self.border)
         
        # Nowbar element
        self.nowbar = ButtonDisplay(pos=(pos[0], pos[1] + 0.5*size[1])) # nowbar is single button for now (single track) but could be a line for multi-track
        self.add(self.nowbar)

        # Gems
        self.gems = []
        for i in range(20):
            appear_time = 2*i + 0.5
            gem = GemDisplay(key_times=[appear_time, appear_time+0.5, appear_time+1, appear_time+1.5], track=self)
            self.gems.append(gem)
            self.add(gem)
    
    def on_button_down(self, button):
        self.nowbar.on_button_down()

    def on_button_up(self, button):
        self.nowbar.on_button_up()

    def on_resize(self, win_size):
        pass

    def on_update(self, now_time):
        self.nowbar.on_update()
        for gem in self.gems:
            gem.on_update(now_time)