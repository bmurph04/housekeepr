from kivy.graphics.instructions import InstructionGroup
from scene import SunRoom, LaundryRoom, LivingRoom
from song_data import SongData
from scene_timing import SceneTiming
from imslib.gfxutil import KFAnim
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle
from imslib.gfxutil import CLabelRect, CRectangle, KFAnim
from sprite import Sprite

from config import SUN_ROOM, LAUNDRY_ROOM, LIVING_ROOM, trash_limit


class CenterMeters(InstructionGroup):
    def __init__(self, icon_names):
        super(CenterMeters, self).__init__()

        # Append default icons so the length is 3
        while len(icon_names) < 3:
            icon_names.append("./data/images/LightOrb-Blue.png")

        self.spacing = 200
        self.size = 250

        self.colors = []
        self.scenes = []
        for n in icon_names:
            self.colors.append(Color(0.0, 1.0, 0.0, 1.0))
            self.scenes.append(CRectangle(source=n))
            self.add(self.colors[-1])
            self.add(self.scenes[-1])

    def on_update(self, values):
        assert 2 <= len(values) <= 3

        if len(values) == 2:
            self.scenes[0].cpos = (Window.width/2 - self.spacing/2, Window.height/2)
            self.scenes[1].cpos = (Window.width/2 + self.spacing/2, Window.height/2)
            self.scenes[2].cpos = (-100, -100)
        else:
            self.scenes[0].cpos = (Window.width/2 - self.spacing, Window.height/2)
            self.scenes[1].cpos = (Window.width/2, Window.height/2)
            self.scenes[2].cpos = (Window.width/2 + self.spacing, Window.height/2)

        for i, v in enumerate(values):
            self.colors[i].r = (v ** 0.5) * 2
            self.colors[i].g = ((1.0 - v) ** 2) * 2
            self.scenes[i].csize = (self.size * v, self.size * v)


class SceneDisplay(InstructionGroup):
    def __init__(self, level_name, level_data, audio_ctrl, level_scene_timings=None):
        super(SceneDisplay, self).__init__()

        self.scenes = []
        self.last_num_visible_scenes = 0
        self.num_visible_scenes = 0
        self.time = 0
        self.transition_time = 0
        self.active_scene = 0
        self.level_name = level_name
        self.scene_timings = None
        if level_scene_timings is not None:
            self.scene_timings = SceneTiming(scene_timings_path=level_scene_timings, func=self.update_visible_scenes)

        icon_names = []
        for scene, (gems_file, cues_file) in level_data.items():
            if scene == SUN_ROOM:
                self.scenes.append(SunRoom(SongData(gems_file, cues_file), audio_ctrl))
                icon_names.append("./data/images/LightOrb-Blue.png")
            elif scene == LAUNDRY_ROOM:
                self.scenes.append(LaundryRoom(SongData(gems_file, cues_file), audio_ctrl))
                icon_names.append("./data/images/jeans.png")
            elif scene == LIVING_ROOM:
                self.scenes.append(LivingRoom(SongData(gems_file, cues_file), audio_ctrl))
                icon_names.append("./data/images/paper_temp.png")
            else:
                raise NameError(f"scene {scene} does not exist in config")

        self.pos_anims = [KFAnim((0, 0)), KFAnim((0, 0)), KFAnim((0, 0))]
        self.size_anims = [KFAnim((0, 0)), KFAnim((0, 0)), KFAnim((0, 0))]
        self.dark_color = Color(0, 0, 0, 0.5)
        self.overlays = [Rectangle(size=(0,0)), Rectangle(size=(0,0)), Rectangle(size=(0,0))]
        self.meters = CenterMeters(icon_names)

        self.update_visible_scenes(1)
        self.transition_time = 99999

    def update_visible_scenes(self, num_visible, reset_transition=True):
        # indicate that a scene is being added
        num_visible = min(max(num_visible, 0), len(self.scenes))
        
        if self.level_name == 'afx':
            if num_visible == 2:
                self.incoming_scene_text = CLabelRect(text="Use number keys [1] [2] to switch scenes. keep an eye on the meters!", font_name="data/fonts/PixelifySans-VariableFont_wght.ttf", cpos=(Window.width/2, Window.height/2 + 100))
                self.add(self.incoming_scene_text)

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

        # Restore meters
        if self.meters in self.children:
            self.remove(self.meters)
        if self.num_visible_scenes > 1:
            self.add(self.meters)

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
        values = []
        for i in range(self.num_visible_scenes):
            self.scenes[i].on_update(time, dt)
            values.append(self.scenes[i].trash_meter / trash_limit)

        # Only show meters when more than one scene is visible
        if len(values) > 1:
            self.meters.on_update(values)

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
