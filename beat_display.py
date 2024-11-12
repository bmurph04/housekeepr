from kivy.graphics.instructions import InstructionGroup
from kivy.graphics import Color, Line
from kivy.core.window import Window

from config import beat_marker_len, nowbar_h, time_span

class BeatDisplay(InstructionGroup):
    def __init__(self, time, beat_num):
        super(BeatDisplay, self).__init__()

        self.time = time  # the timestamp (in seconds) of this beat in the song (ie, when does this beat occur?)
        self.color = Color(hsv=(.1, .8, 1)) # color of this beat line
        self.line = Line(width = 3) # line object to be drawn / animated in on_update()

        self.add(self.color)
        self.add(self.line)
    
    def time_to_ypos(time):
        ypos = Window.height/time_span * time + (nowbar_h * Window.height)
        return ypos

    def on_update(self, now_time):
        x1 = (1 - beat_marker_len) * Window.width / 2
        x2 = x1 + beat_marker_len * Window.width
        y = self.time_to_ypos(self.time - now_time) 
        self.line.points = [x1, y, x2, y]

        if y > Window.height or y < 0:
            return False
        return True
