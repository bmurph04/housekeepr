from config import nowbar_h, nowbar_w_margin
from kivy.graphics.instructions import InstructionGroup
from kivy.graphics import Color, Ellipse
from kivy.core.window import Window

from imslib.gfxutil import CEllipse

class ButtonDisplay(InstructionGroup):
    def __init__(self, pos, key):
        super(ButtonDisplay, self).__init__()
        self.key = key
        self.pos = pos
        self.ellipse = CEllipse(cpos=self.pos, size=(50, 50))
        self.color = Color(hsv=(.1, .2, 1))
        self.add(self.color)
        self.add(self.ellipse)

    def set_pos(self, pos):
        self.pos = pos
        self.ellipse.cpos = pos

    # displays when button is pressed down
    def on_button_down(self, button):
        if button != self.key:
            return

        self.old_color = self.color.hsv
        self.color.hsv = (.1, .3, 0.5)
        self.ellipse.csize = (30, 30)

    # back to normal state
    def on_button_up(self, button):
        if button != self.key:
            return

        self.color.hsv = self.old_color
        self.ellipse.csize = (50, 50)

    def on_update(self):
        return True
    
    def lane_to_xpos(self, lane):
        return Window.width * (nowbar_w_margin + (1 - nowbar_w_margin * 2) * (lane / 5))
    
