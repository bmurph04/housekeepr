from imslib.gfxutil import CEllipse, CRectangle

from kivy.graphics.instructions import InstructionGroup
from kivy.graphics import Color
from kivy.core.window import Window

from config import freeze_length, hit_window, time_span

class GemDisplay(InstructionGroup):
    def __init__(self, g_idx, g_lane, key_times, track, ps=None):
        """
        key_times: a list of timestamps (in seconds) that the gem will hit the track
                   the first timestamp is the time the gem appears on the right side of the screen
                   the next timestamps are the times the gem gets some propagating animation (usually corresponding to the kick drum)
                   the last timestamp is the time the gem overlaps the nowbar

        The gem moves from the right side of the screen to the nowbar on the left side in multiple phases (hitting beats along the way)
        """
        super(GemDisplay, self).__init__()

        assert len(key_times) >= 2
        self.g_idx = g_idx
        self.g_lane = g_lane

        self.appear_time = key_times[0]
        self.hit_time = key_times[-1]
        self.bubble_times = key_times[:-1] # the timestamps (in seconds) of the gem hitting the track

        print(f'Gem {g_idx} lane {g_lane} appear time {self.appear_time} hit time {self.hit_time} bubble times {self.bubble_times}')
        self.track = track
        self.ps = ps

        self.x_pos_init = self.track.x_right

        # color is correlated to lane
        self.color = Color(hsv=(0.5, 1, 1))
        self.ellipse = CRectangle(csize=(50, 50), source='data/images/LightOrb-Blue.png')
        
        self.first_hit = False
        self.add(self.color)
        self.add(self.ellipse)

    def time_to_animation(self, time):
        if time < self.appear_time:
            return
 
        anim_time_windows = [(self.appear_time, self.appear_time + freeze_length)] + \
                            [(bubble_time, bubble_time + freeze_length) for bubble_time in self.bubble_times]
        for anim_time_start, anim_time_end in anim_time_windows:
            if anim_time_start < time < anim_time_end:
                # TODO
                self.color.hsv = (0.7, 1, 1)
                self.ellipse.csize = (60, 60)
                return

        self.ellipse.size = (50, 50)
        self.color.hsv = (0.5, 1, 1)

    def time_to_xpos(self, time):
        if time < self.appear_time:
            return -1000 # appears off screen

        if time < self.hit_time - time_span:
            xpos = self.x_pos_init
            return xpos

        distance_to_cover = self.x_pos_init - self.track.x_left
        xpos = self.x_pos_init - distance_to_cover * (time - self.hit_time) / time_span
        return xpos
 
    def on_hit(self):
        self.remove(self.ellipse)
        self.ps.emitter_x = self.ellipse.cpos[0]
        self.ps.emitter_y = self.ellipse.cpos[1]
        self.ps.start(duration=0.05)
    
    def on_pass(self):
        self.color.hsv = (0, 0, 0.5)
    
    def on_resize(self, win_size):
        x = self.time_to_xpos(self.hit_time)
        y = Window.height/2
        self.ellipse.cpos = (x, y)
    
    def get_hit_window(self):
        return (self.hit_time - hit_window / 2, self.hit_time + hit_window / 2)
    
    def get_lane(self):
        return self.g_lane

    def on_update(self, now_time):
        # update animations
        self.time_to_animation(now_time)

        # update position
        x = self.time_to_xpos(now_time)
        y = self.track.pos[1] + self.track.size[1]/2
        self.ellipse.cpos = (x, y)

        if x > Window.width or x < 0:
            return False
        return True