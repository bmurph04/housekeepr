from imslib.gfxutil import topleft_label, resize_topleft_label, CLabelRect, CEllipse, CRectangle
from imslib.kivyparticle import ParticleSystem

from kivy.graphics.instructions import InstructionGroup
from kivy.graphics import Color, Ellipse, Line, Rectangle
from kivy.core.window import Window
from kivy.uix.label import Label

from beat_display import BeatDisplay
from gem_display import GemDisplay

from config import time_span, nowbar_h, nowbar_w_margin, beat_marker_len

class GameDisplay(InstructionGroup):
    def __init__(self, song_data, ps):
        super(GameDisplay, self).__init__()
        self.beat_data = song_data.get_beats()
        self.gem_data = song_data.get_gems()
        self.ps = ps

        self.beats = [BeatDisplay(*b) for b in self.beat_data]
        for b in self.beats:
            self.add(b)
 
        self.gems = [GemDisplay(*g, self.ps) for g in self.gem_data]
        for g in self.gems:
            self.add(g)

        self.buttons_map = {}
        self.buttons = [] # list of buttons
        for i in range(1):
            b = ButtonDisplay((300, 300)) # hard corded pos for now
            self.buttons_map[i] = b
            self.buttons.append(b)

        for b in self.buttons:
            self.add(b)

        # TODO write code to draw the nowbar here (make it a white line)
        self.color = Color(hsv=(0, 0, 1)) # color of this beat line
        self.add(self.color)

        line_y = nowbar_h * Window.height
        line_left_x = nowbar_w_margin * Window.width
        line_right_x = (1 - nowbar_w_margin) * Window.width
        self.nowbar = Line(points=[line_left_x, line_y, line_right_x, line_y], width=3)
        self.add(self.nowbar)

    def get_num_object(self):
        return len(self.children)

    def on_update(self, now_time):
        for b in self.beats:
            vis = b.on_update(now_time)
            # TODO write optimization code here
            if vis and b not in self.children:
                self.add(b)
            elif not vis and b in self.children:
                self.remove(b)

        for g in self.gems:
            vis = g.on_update(now_time)
            if vis and g not in self.children:
                self.add(g)
            elif not vis and g in self.children:
                self.remove(g)
            
        for b in self.buttons:
            b.on_update()

class Track(InstructionGroup):
    def __init__(self, pos, size, buttons):
        """
        pos: tuple (x, y) of the lower left corner of the track
        size: tuple (width, height) of the track
        buttons: list of nowbar buttons. Must be InstructionGroup and implement set_pos(), on_button_down(), on_button_up(), on_update()
        """
        super(Track, self).__init__()
        
        # Track line element
        self.pos = pos
        self.size = size

        # Highlight the track boundaries
        self.border_color = Color(hsv=(0, 0, 1))
        self.add(self.border_color)
        self.border = Rectangle(pos=pos, size=size)
        self.add(self.border)
         
        # Nowbar buttons
        self.buttons = buttons
        for i, b in enumerate(self.buttons):
            x = pos[0]
            y = (pos[1] + 0.5 * size[1]) + 100 * (i - len(self.buttons) // 2)
            b.set_pos((x, y))
            self.add(b)

        # Gems
        self.gem = GemDisplay(time=0.5, track=self)
        self.add(self.gem)
    
    def on_button_down(self, button):
        for b in self.buttons:
            b.on_button_down(button)

    def on_button_up(self, button):
        for b in self.buttons:
            b.on_button_up(button)

    def on_resize(self, win_size):
        pass

    def on_update(self, now_time):
        for b in self.buttons:
            b.on_update()
        self.gem.on_update(now_time)
