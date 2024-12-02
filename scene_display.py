from kivy.graphics.instructions import InstructionGroup
from scene import SunRoom, LaundryRoom, LivingRoom
from song_data import SongData
from scene_timing import SceneTiming
from imslib.gfxutil import KFAnim
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle

from config import SUN_ROOM, LAUNDRY_ROOM, LIVING_ROOM

class SceneDisplay(InstructionGroup):
    def __init__(self, level_data, audio_ctrl, level_scene_timings=None):
        super(SceneDisplay, self).__init__()

        self.scenes = []
        self.last_num_visible_scenes = 0
        self.num_visible_scenes = 0
        self.time = 0
        self.transition_time = 0
        self.active_scene = 0
        self.scene_timings = None
        if level_scene_timings is not None:
            self.scene_timings = SceneTiming(scene_timings_path=level_scene_timings, func=self.update_visible_scenes)

        for scene, (gems_file, cues_file) in level_data.items():
            if scene == SUN_ROOM:
                self.scenes.append(SunRoom(SongData(gems_file, cues_file), audio_ctrl))
            elif scene == LAUNDRY_ROOM:
                self.scenes.append(LaundryRoom(SongData(gems_file, cues_file), audio_ctrl))
            elif scene == LIVING_ROOM:
                self.scenes.append(LivingRoom(SongData(gems_file, cues_file), audio_ctrl))
            else:
                raise NameError(f"scene {scene} does not exist in config")

        self.pos_anims = [KFAnim((0, 0)), KFAnim((0, 0)), KFAnim((0, 0))]
        self.size_anims = [KFAnim((0, 0)), KFAnim((0, 0)), KFAnim((0, 0))]
        self.dark_color = Color(0, 0, 0, 0.75)
        self.overlays = [Rectangle(size=(0,0)), Rectangle(size=(0,0)), Rectangle(size=(0,0))]

        self.update_visible_scenes(1)
        self.transition_time = 99999

    def update_visible_scenes(self, num_visible, reset_transition=True):
        num_visible = min(max(num_visible, 0), len(self.scenes))

        if reset_transition:
            self.last_num_visible_scenes = self.num_visible_scenes
            self.num_visible_scenes = num_visible
            self.transition_time = 0

        old_visible = self.last_num_visible_scenes

        anim_time = 0.75
        self.pos_anims[0] = KFAnim( # Top left
            (0, 0, 0 if old_visible == 1 else Window.height/2),
            (anim_time, 0, 0 if num_visible == 1 else Window.height/2)
        )
        self.pos_anims[1] = KFAnim( # Bottom
            (0, 0, 0),
            (anim_time, 0, 0)
        )
        self.pos_anims[2] = KFAnim( # Top right
            (0, Window.width if old_visible < 3 else Window.width/2, Window.height/2),
            (anim_time, Window.width if num_visible < 3 else Window.width/2, Window.height/2)
        )

        self.size_anims[0] = KFAnim( # Top left
            (0, Window.width if old_visible < 3 else Window.width/2,
             Window.height if old_visible == 1 else Window.height/2),
            (anim_time, Window.width if num_visible < 3 else Window.width/2,
             Window.height if num_visible == 1 else Window.height/2)
        )
        self.size_anims[1] = KFAnim( # Bottom
            (0, Window.width, 0 if old_visible == 1 else Window.height/2),
            (anim_time, Window.width, 0 if num_visible == 1 else Window.height/2)
        )
        self.size_anims[2] = KFAnim( # Top right
            (0, 0 if old_visible < 3 else Window.width/2, Window.height/2),
            (anim_time, 0 if num_visible < 3 else Window.width/2, Window.height/2)
        )

        # Update visible canvas elements
        for i, scene in enumerate(self.scenes):
            if scene.bg not in self.children:
                self.add(scene.bg)

            if i >= self.num_visible_scenes:
                for elem in scene.get_canvas_elements():
                    if elem in self.children:
                        self.remove(elem)
            else:
                for elem in scene.get_canvas_elements():
                    if elem not in self.children:
                        self.add(elem)

        # Restore overlays at the end of the draw list
        if self.dark_color in self.children:
            self.remove(self.dark_color)
        self.add(self.dark_color)
        for overlay in self.overlays:
            if overlay in self.children:
                self.remove(overlay)
            self.add(overlay)

    def set_active_scene(self, idx):
        self.active_scene = min(idx, self.num_visible_scenes - 1)

    def on_button_down(self, key):
        self.scenes[self.active_scene].on_button_down(key)

        # # Test
        # if key == 'w':
        #     self.update_visible_scenes(self.num_visible_scenes + 1)
        # elif key == 's':
        #     self.update_visible_scenes(self.num_visible_scenes - 1)

    def on_button_up(self, key):
        self.scenes[self.active_scene].on_button_up(key)

    def on_update(self, time):
        dt = time - self.time
        self.transition_time += dt
        self.time = time

        if self.scene_timings is not None:
            self.scene_timings.on_update(time)

        # Update all visible scenes
        for i in range(self.num_visible_scenes):
            self.scenes[i].on_update(time, dt)
        self.on_resize((Window.width, Window.height))

    def on_resize(self, win_size):
        # Refresh anims with new screen sizes
        self.update_visible_scenes(self.num_visible_scenes, reset_transition=False)

        for i, scene in enumerate(self.scenes):
            overlay = self.overlays[i]
            pos = self.pos_anims[i].eval(self.transition_time)
            size = self.size_anims[i].eval(self.transition_time)
            scene.on_resize(pos, size)
            if i != self.active_scene:
                overlay.pos = pos
                overlay.size = size
            else:
                overlay.size = (0, 0)
