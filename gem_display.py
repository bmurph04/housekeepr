from kivy.graphics import Color
from imslib.gfxutil import CEllipse, CRectangle

from kivy.graphics.instructions import InstructionGroup
from kivy.core.window import Window

from config import freeze_length, hit_window, lane_to_source, time_span

class GemDisplay(InstructionGroup):
    def __init__(self, g_idx, g_lane, key_times, track, ps=None):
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

        self.track = track
        self.ps = ps

        self.color = Color(1.0, 1.0, 1.0)
        self.gem_size = (160, 160)
        self.ellipse = CRectangle(csize=self.gem_size, source=lane_to_source[self.g_lane])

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
            xpos = self.x_pos_init if self.g_lane == 0 else self.x_pos_init + 30
            return xpos

        distance_to_cover = self.x_pos_init - self.track.pos[0]
        xpos = self.x_pos_init - distance_to_cover * (time - start_time) / actual_time_span
        # TODO: don't hard code the 200
        if xpos < self.track.pos[0] - 200: # this is needed if the scene's position does not touch the left edge of the screen
            return -1000 # off screen
        return xpos

    def on_hit(self):
        self.remove(self.ellipse)

    def on_pass(self):
        self.remove(self.ellipse)

    def on_resize(self, win_size):
        x = self.time_to_xpos(self.hit_time)
        y = Window.height/2
        self.ellipse.cpos = (x, y)

    def get_hit_window(self):
        return (self.hit_time - hit_window / 2, self.hit_time + hit_window / 2)

    def get_lane(self):
        return self.g_lane

    def on_update(self, now_time):
        # Update init pos in case of resize
        self.x_pos_init = self.track.pos[0] + self.track.size[0]

        # update animations
        self.time_to_animation(now_time)

        # update position
        x = self.time_to_xpos(now_time)
        y = self.track.pos[1] + self.track.size[1]/2
        self.ellipse.cpos = (x, y)

        if x > Window.width or x < 0:
            return False
        return True

class LaundryGemDisplay(GemDisplay):
    def __init__(self, g_idx, g_lane, key_times, track, ps=None):
        """
        key_times: a list of timestamps (in seconds) that the gem will hit the track
                   the first timestamp is the time the gem appears on the right side of the screen
                   the next timestamps are the times the gem gets some propagating animation (usually corresponding to the kick drum)
                   the last timestamp is the time the gem overlaps the nowbar

        The gem moves from the right side of the screen to the nowbar on the left side in multiple phases (hitting beats along the way)
        """
        super(LaundryGemDisplay, self).__init__(g_idx, g_lane, key_times, track, ps)

        # assert len(key_times) >= 2
        self.g_idx = g_idx
        self.g_lane = g_lane

        self.appear_time = key_times[0] - 0.25 # appear a bit before the bubbling (on a beat division) to give players a chance + ability to see full bubbling
        # TODO: should probably also make this hard-coded 0.25 number a proportion of the tempo as well
        self.hit_time = key_times[-1]
        self.bubble_times = key_times[:-1] # the timestamps (in seconds) of the gem hitting the track

        self.track = track
        self.ps = ps

        self.x_pos_init = self.track.pos[0] + self.track.size[0]

        self.color = Color(1.0, 1.0, 1.0)
        self.gem_size = (80, 80)
        self.ellipse = CRectangle(csize=self.gem_size, source=lane_to_source[self.g_lane])
        
        self.add(self.color)
        self.add(self.ellipse)

    def time_to_xpos(self, time):
        if time < self.appear_time:
            return -1000 # appears off screen

        actual_time_span = min(time_span, self.hit_time - self.appear_time)
        start_time = self.hit_time - actual_time_span
        if time < start_time:
            xpos = self.x_pos_init + self.g_lane * 30
            return xpos

        distance_to_cover = self.x_pos_init - self.track.pos[0]
        xpos = self.x_pos_init - distance_to_cover * (time - start_time) / actual_time_span
        # TODO: don't hard code the 200
        if xpos < self.track.pos[0] - 200: # this is needed if the scene's position does not touch the left edge of the screen
            return -1000 # off screen
        return xpos
