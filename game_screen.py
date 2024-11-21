from imslib.core import BaseWidget, run, lookup
from imslib.audio import Audio
from imslib.mixer import Mixer
from imslib.wavegen import WaveGenerator
from imslib.wavesrc import WaveBuffer, WaveFile
from imslib.gfxutil import topleft_label, resize_topleft_label, CLabelRect, CEllipse, CRectangle, KFAnim, AnimGroup
from imslib.kivyparticle import ParticleSystem
from imslib.screen import Screen

from kivy.graphics.instructions import InstructionGroup
from kivy.graphics import Color, Ellipse, Line, Rectangle
from kivy.core.window import Window
from kivy.uix.label import Label

from audio_controller import AudioController
from track import Track
from player import Player
from song_data import SongData

# VFX
from sprite import Sprite
from screen_fx import Vignette, Laser

# Track
# Audio controller
# Screens: Main menu, game screen, end screen
from button_display import ButtonDisplay
from scene import SunRoom, LaundryRoom, LivingRoom

class SceneDisplay(InstructionGroup):
    def __init__(self, sun_song_data, laundry_song_data, living_song_data, audio_ctrl):
        super(SceneDisplay, self).__init__()

        self.scenes = []
        self.num_visible_scenes = 0
        self.time = 0
        self.transition_time = 0
        self.active_scene = 0

        self.sun_song_data = sun_song_data
        self.laundry_song_data = laundry_song_data
        self.living_song_data = living_song_data

        self.sun_room_scene = SunRoom(
            scene_pos=(0, 0),
            scene_size=(0, 0),
            song_data=self.sun_song_data,
            audio_ctrl=audio_ctrl
        )
        self.laundry_room_scene = LaundryRoom(
            scene_pos=(0, 0),
            scene_size=(0, 0),
            song_data=self.laundry_song_data,
            audio_ctrl=audio_ctrl
        )
        self.living_room_scene = LivingRoom(
            scene_pos=(0, 0),
            scene_size=(0, 0),
            song_data=self.living_song_data,
            audio_ctrl=audio_ctrl
        )
        self.scenes.append(self.sun_room_scene)
        self.scenes.append(self.laundry_room_scene)
        self.scenes.append(self.living_room_scene)
        self.pos_anims = [KFAnim((0, 0)), KFAnim((0, 0)), KFAnim((0, 0))]
        self.size_anims = [KFAnim((0, 0)), KFAnim((0, 0)), KFAnim((0, 0))]
        self.dark_color = Color(0, 0, 0, 0.75)
        self.overlays = [Rectangle(), Rectangle(), Rectangle()]

        self.update_visible_scenes(1)
        self.transition_time = 99999

    def update_visible_scenes(self, num_visible):
        old_visible = self.num_visible_scenes
        self.num_visible_scenes = num_visible
        self.transition_time = 0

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
                if scene.track in self.children:
                    self.remove(scene.track)
            elif scene.track not in self.children:
                self.add(scene.track)

        # Restore overlays at the end of the draw list
        if self.dark_color in self.children:
            self.remove(self.dark_color)
        self.add(self.dark_color)
        for overlay in self.overlays:
            if overlay in self.children:
                self.remove(overlay)
            self.add(overlay)

    def set_active_scene(self, idx):
        self.active_scene = idx

    def on_button_down(self, key):
        self.scenes[self.active_scene].on_button_down(key)

        # Test
        if key == 'w':
            self.update_visible_scenes(self.num_visible_scenes + 1)
        elif key == 's':
            self.update_visible_scenes(self.num_visible_scenes - 1)

    def on_button_up(self, key):
        self.scenes[self.active_scene].on_button_up(key)

    def on_update(self, time):
        dt = time - self.time
        self.transition_time += dt
        self.time = time

        # Update every track in every scene
        self.scenes[self.active_scene].on_update(time)

        self.on_resize((Window.width, Window.height))

    def on_resize(self, win_size):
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


class GameScreen(Screen):
    def __init__(self, globals, **kwargs):
        super(GameScreen, self).__init__(always_update=False, **kwargs)

        self.sun_song_data = SongData(gems_file='data/annotations/misc_lvl_gems.txt', cues_file='data/annotations/misc_lvl_cues.txt')
        self.laundry_song_data = SongData(gems_file='data/annotations/epiano_gems.txt', cues_file='data/annotations/epiano_cues.txt')
        self.living_song_data = SongData(gems_file='data/annotations/afx_gems.txt', cues_file='data/annotations/afx_cues.txt')

        self.scene_display = SceneDisplay(self.sun_song_data, self.laundry_song_data, self.living_song_data, globals.audio_controller)
        self.canvas.add(self.scene_display)

        # TODO: figure this out
        self.note_ps = ParticleSystem("data/particles/stars.pex")

        # Add visual mapping directions to colors for the user (can delete later)
        vis_help_x_axis = Line(points=(Window.width - 150, 150, Window.width - 100, 150), width=2.5)
        vis_help_y_axis = Line(points=(Window.width - 150, 100, Window.width - 150, 200), width=2.5)
        self.canvas.add(vis_help_x_axis)
        self.canvas.add(vis_help_y_axis)

        blue_orb = CRectangle(cpos=(Window.width-150, 200), csize=(50,50), source='data/images/LightOrb-Blue.png')
        green_orb = CRectangle(cpos=(Window.width-100, 150), csize=(50,50), source='data/images/LightOrb-Green.png')
        red_orb = CRectangle(cpos=(Window.width-150, 100), csize=(50,50), source='data/images/LightOrb-Red.png')
        self.canvas.add(blue_orb)
        self.canvas.add(green_orb)
        self.canvas.add(red_orb)

        self.add_widget(self.note_ps)

        ##### VFX ####

        self.vfx_test = Sprite((Window.width/2 - 200, Window.height/2 - 20), (320, 320), "vfx_ring", 50, loop=True)
        self.vfx_test.play()
        self.canvas.add(self.vfx_test)
        
        self.hit_effect = Sprite((Window.width/2, Window.height/2), (320, 320), "vfx_ring", 70, loop=False)
        self.hit_effect.set_pos(self.scene_display.scenes[0].track.buttons[0].pos)
        self.canvas.add(self.hit_effect)

        
        self.anim_group = AnimGroup()
        self.canvas.add(self.anim_group)
        ##############

        self.player = Player(globals.audio_controller, self.hit_effect, self.instantiate_screen_fx)
        self.player.set_active_scene(self.scene_display.scenes[0])

        self.on_resize((Window.width, Window.height))

    def instantiate_screen_fx(self):
        # vignette = Vignette(color=Color(1, 0.75, 0.3), start_alpha=1, duration=0.9)
        vignette = Vignette(random_color=True, start_alpha=1, duration=1.1)
        self.anim_group.add(vignette)

        # TODO: revisit
        #laser = Laser(random_color=True, start_alpha=0.6, duration=0.26)
        #self.anim_group.add(laser)

    def on_key_down(self, keycode, modifiers):
        if keycode[1] == 'p':
            self.globals.audio_controller.toggle()
            return

        for i, k in enumerate(['1', '2', '3']):
            if keycode[1] == k:
                self.player.set_active_scene(self.scene_display.scenes[i])
                self.scene_display.set_active_scene(i)
                break

        self.player.on_button_down(keycode[1])
        self.scene_display.on_button_down(keycode[1])

    def on_key_up(self, keycode):
        self.player.on_button_up(keycode[1])
        self.scene_display.on_button_up(keycode[1])

    def on_update(self):
        time = self.globals.audio_controller.get_time() # time of song in seconds
        self.globals.on_update()
        self.player.on_update(time)
        self.scene_display.on_update(time)

        # vfx update
        self.vfx_test.on_update(time)
        self.hit_effect.on_update(time)
        self.anim_group.on_update()

    def on_resize(self, win_size):
        self.scene_display.on_resize(win_size)
