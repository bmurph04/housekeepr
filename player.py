from config import SUN_ROOM, LAUNDRY_ROOM, LIVING_ROOM, hit_fx
# Handles game logic and keeps track of score.
# Controls the GameDisplay and AudioCtrl based on what happens
class Player(object):
    def __init__(self, audio_ctrl, hit_effect, screen_callback):
        super(Player, self).__init__()

        self.active_scene = None
        self.gems = None

        self.time = 0
        self.score = 0
        self.audio_ctrl = audio_ctrl
        self.hit_effect = hit_effect
        self.callback = screen_callback

    def set_active_scene(self, scene):
        if scene == self.active_scene:
            return

        if self.active_scene:
            self.active_scene.is_active = False
        
            # For every gem that is currently on the screen being switched from, remove it
            gem_idx = self.active_scene.gem_start
            while gem_idx < len(self.gems) and self.gems[gem_idx].get_appear_time() < self.time:
                if self.gems[gem_idx].get_appear_time() <= self.time <= self.gems[gem_idx].get_hit_window()[1]:
                    self.gems[gem_idx].on_pass()
                gem_idx += 1
            self.active_scene.gem_start = gem_idx
        
        
        scene.is_active = True
        self.active_scene = scene
        self.gems = scene.track.gems

        # Update gem start such that any gems that were skipped while
        # the scene was inactive do not count as missed and are not shown
        gem_idx = scene.gem_start
        while gem_idx < len(self.gems) and max(0, self.gems[gem_idx].get_appear_time()) < self.time: # max() used for first gem whose appear time is a negative value (-0.25)
            self.gems[gem_idx].on_pass()
            gem_idx += 1
        scene.gem_start = gem_idx
            
    # called by MainWidget
    def on_button_down(self, button):
        lane = self.active_scene.get_lane_from_button(button)
        if lane is None:
            return

        # Check for correct note
        hit_idx = -1
        for i in range(self.active_scene.gem_start, len(self.gems)):
            gem = self.gems[i]

            g_lane = gem.get_lane()
            if g_lane is None or lane != g_lane:
                continue

            hit_start, hit_end = gem.get_hit_window()
            if self.time < hit_start or self.time > hit_end:
                continue

            hit_idx = i

            break

        if hit_idx != -1:
            self.active_scene.gem_start = hit_idx + 1
            self.audio_ctrl.set_mute(False)
            self.score += self.active_scene.on_gem_hit(hit_idx, self.hit_effect)
            self.callback(self.gems[hit_idx])
            self.audio_ctrl.play_hit_fx(hit_fx[self.active_scene.name])
        else:
            self.audio_ctrl.play_miss_fx()
            self.active_scene.trash_meter += 1.25

    # called by MainWidget
    def on_button_up(self, button):
        pass

    # needed to check for pass gems (ie, went past the slop window)
    def on_update(self, time):
        self.time = time

        # Check for passed gems
        for i in range(self.active_scene.gem_start, len(self.gems)):
            gem = self.gems[i]
            hit_start, hit_end = gem.get_hit_window()
            if self.time <= hit_end:
                continue

            self.active_scene.on_gem_pass(i)
            self.audio_ctrl.set_mute(True)
            self.audio_ctrl.play_miss_fx()
            self.active_scene.gem_start = i + 1

