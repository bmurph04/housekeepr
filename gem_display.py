from kivy.graphics import Color
from imslib.gfxutil import CEllipse, CRectangle

from kivy.graphics.instructions import InstructionGroup
from kivy.core.window import Window

from config import freeze_length, hit_window, lane_to_source, time_span

class GemDisplay(InstructionGroup):
    def __init__(self, g_idx, g_lane, key_times, ps=None):
        """
        key_times: a list of timestamps (in seconds) that the gem will hit the track
                   the first timestamp is the time the gem appears on the right side of the screen
                   the next timestamps are the times the gem gets some propagating animation (usually corresponding to the kick drum)
                   the last timestamp is the time the gem overlaps the nowbar
        type: 'sun' or 'laundry'
        The gem moves from the right side of the screen to the nowbar on the left side in multiple phases (hitting beats along the way)
        """
        super(GemDisplay, self).__init__()

        assert len(key_times) >= 2
        self.g_idx = g_idx
        self.g_lane = g_lane

        self.appear_time = key_times[0] - 0.25 # appear a bit before the bubbling (on a beat division) to give players a chance + ability to see full bubbling
        # TODO: should probably also make this hard-coded 0.25 number a proportion of the tempo as well
        self.hit_time = key_times[-1]
        self.bubble_times = key_times[:-1] # the timestamps (in seconds) of the gem hitting the track

        self.ps = ps

        self.color = Color(1.0, 1.0, 1.0)
        self.gem_size = (160, 160)
        self.ellipse = CRectangle(cpos=(-1000, 0), csize=self.gem_size, source=lane_to_source[self.g_lane])

        self.add(self.color)
        self.add(self.ellipse)

    def time_to_animation(self, time):
        if time < self.appear_time:
            return

        anim_time_windows = \
                            [(bubble_time, bubble_time + freeze_length) for bubble_time in self.bubble_times]
        for anim_time_start, anim_time_end in anim_time_windows:
            if anim_time_start < time < anim_time_end:
                # TODO
                self.ellipse.csize = (self.gem_size[0] * 1.5, self.gem_size[1] * 1.5)
                return

        self.ellipse.size = self.gem_size

    def time_to_xpos(self, time):
        if time < self.appear_time:
            return -1000 # appears off screen

        actual_time_span = min(time_span, self.hit_time - self.appear_time)
        start_time = self.hit_time - actual_time_span
        if time < start_time:
            xpos = self.start_xpos
            return xpos

        distance_to_cover = self.start_xpos - self.end_xpos
        xpos = self.start_xpos - distance_to_cover * (time - start_time) / actual_time_span
        # TODO: don't hard code the 200
        if xpos < self.end_xpos - 200: # this is needed if the scene's position does not touch the left edge of the screen
            return -1000 # off screen
        return xpos
    
    def set_key_pos(self, start_xpos, end_xpos, ypos):
        self.start_xpos, self.end_xpos, self.ypos = start_xpos, end_xpos, ypos

    def on_hit(self):
        self.remove(self.ellipse)

    def on_pass(self):
        self.remove(self.ellipse)

    def on_resize(self, win_size):
        x = self.time_to_xpos(self.hit_time)
        y = Window.height/2
        self.ellipse.cpos = (x, y)

    def get_hit_window(self):
        return (self.hit_time - hit_window, self.hit_time + hit_window)
    
    def get_appear_time(self):
        return self.appear_time

    def get_lane(self):
        return self.g_lane

    def on_update(self, now_time):

        # update animations
        self.time_to_animation(now_time)

        # update position
        x = self.time_to_xpos(now_time)
        self.ellipse.cpos = (x, self.ypos)

        if x > Window.width or x < 0:
            return False
        return True

class LaundryGemDisplay(GemDisplay):
    def __init__(self, g_idx, g_lane, key_times, ps=None):
        """
        key_times: a list of timestamps (in seconds) that the gem will hit the track
                   the first timestamp is the time the gem appears on the right side of the screen
                   the next timestamps are the times the gem gets some propagating animation (usually corresponding to the kick drum)
                   the last timestamp is the time the gem overlaps the nowbar

        The gem moves from the right side of the screen to the nowbar on the left side in multiple phases (hitting beats along the way)
        """
        super(LaundryGemDisplay, self).__init__(g_idx, g_lane, key_times, ps)

        assert len(key_times) >= 2
        self.g_idx = g_idx
        self.g_lane = g_lane

        self.key_times = key_times
        self.appear_time = key_times[0]

        self.ps = ps

        self.color = Color(1.0, 1.0, 1.0)
        self.gem_size = (80, 80)
        self.ellipse = CRectangle(cpos=(-1000, 0), csize=self.gem_size, source=lane_to_source[self.g_lane + 4])
        
        self.add(self.color)
        self.add(self.ellipse)

    def get_hit_window(self):
        return (self.hit_time - hit_window, self.hit_time + hit_window * 1.25)

    def time_to_xpos(self, time):
        if time < self.key_times[0]:
            return -1000  # appears off screen
         
        if time >= self.key_times[-1] + hit_window * 1.25:
            return -1000

        # Find the closest preceding key_time
        current_key_time = self.appear_time
        for key_time in self.key_times:
            if time >= key_time:
                current_key_time = key_time
            else:
                break

        # Calculate the position for the current key_time
        time_index = (self.key_times).index(current_key_time)
        total_distance = self.start_xpos - self.end_xpos
        num_intervals = len(self.bubble_times)
        distance_per_interval = total_distance / num_intervals

        xpos = self.start_xpos - distance_per_interval * time_index

        return xpos
