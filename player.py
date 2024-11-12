# Handles game logic and keeps track of score.
# Controls the GameDisplay and AudioCtrl based on what happens
class Player(object):
    def __init__(self, song_data, audio_ctrl, note_ps):
        super(Player, self).__init__()

        self.active_scene = None
        self.time = 0
        self.score = 0
        self.search_start = 0
        self.song_data = song_data
        self.audio_ctrl = audio_ctrl
        self.note_ps = note_ps

    def set_active_scene(self, scene):
        self.active_scene = scene

    # called by MainWidget
    def on_button_down(self, button):
        lane = self.active_scene.get_lane_from_button(button)
        if lane is None:
            return

        # Check for correct note
        hit_idx = -1
        for i in range(self.search_start, len(self.song_data.gems)):
            gem = self.song_data.gems[i]

            g_lane = self.active_scene.transform_lane(gem.get_lane())
            if g_lane is None or lane != g_lane:
                continue

            hit_start, hit_end = gem.get_hit_window()
            if self.time < hit_start or self.time > hit_end:
                continue

            hit_idx = i

            break

        if hit_idx != -1:
            self.score += 100
            self.search_start = hit_idx + 1
            self.audio_ctrl.set_mute(False)
            self.active_scene.on_gem_hit(hit_idx, self.note_ps)
        else:
            self.audio_ctrl.play_miss_fx()

    # called by MainWidget
    def on_button_up(self, button):
        pass

    # needed to check for pass gems (ie, went past the slop window)
    def on_update(self, time):
        self.time = time

        # Check for passed gems
        for i in range(self.search_start, len(self.song_data.gems)):
            gem = self.song_data.gems[i]
            hit_start, hit_end = gem.get_hit_window()
            if self.time <= hit_end:
                continue

            self.active_scene.on_gem_pass(i)
            self.audio_ctrl.set_mute(True)
            self.audio_ctrl.play_miss_fx()
            self.search_start = i + 1

