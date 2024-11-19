from imslib.core import BaseWidget, run, lookup
from imslib.audio import Audio
from imslib.mixer import Mixer
from imslib.wavegen import WaveGenerator
from imslib.wavesrc import WaveBuffer, WaveFile
from imslib.gfxutil import topleft_label, resize_topleft_label, CLabelRect, CEllipse, CRectangle, AnimGroup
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
from scene import SunRoom

class GameScreen(Screen):
    def __init__(self, globals, **kwargs):
        super(GameScreen, self).__init__(always_update=False, **kwargs)

        self.scenes = [] # Initialize list of scenes that appear on this screen
        
        # Hard code song data for one screen
        self.song_data = SongData(gems_file='data/annotations/misc_lvl_gems.txt', cues_file='data/annotations/misc_lvl_cues.txt')

        # Hard code one scene (sun room) for this screen and a corresponding annotations path.
        self.sun_room_scene = SunRoom(scene_pos=(0,0), scene_size=(Window.width, Window.height), song_data=self.song_data, audio_ctrl=globals.audio_controller)
        self.scenes.append(self.sun_room_scene)

        # TODO: figure this out
        self.note_ps = ParticleSystem("data/particles/stars.pex")

        # Add each scene initialized to the canvas
        for scene in self.scenes:
            self.canvas.add(scene.bg)
            self.canvas.add(scene.track)
            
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
        self.hit_effect.set_pos(self.sun_room_scene.track.buttons[0].pos)
        self.canvas.add(self.hit_effect)

        
        self.anim_group = AnimGroup()
        self.canvas.add(self.anim_group)
        ##############


        
        # self.player = Player(self.sun_room_scene.track.gems, globals.audio_controller, self.note_ps)
        self.player = Player(self.sun_room_scene.track.gems, globals.audio_controller, self.hit_effect, self.instantiate_screen_fx)
        self.player.set_active_scene(self.sun_room_scene)

    def instantiate_screen_fx(self):
        # vignette = Vignette(color=Color(1, 0.75, 0.3), start_alpha=1, duration=0.9)
        vignette = Vignette(random_color=True, start_alpha=1, duration=1.1)
        self.anim_group.add(vignette)

        laser = Laser(random_color=True, start_alpha=0.6, duration=0.26)
        self.anim_group.add(laser)

    def on_key_down(self, keycode, modifiers):
        if keycode[1] == 'p':
            self.globals.audio_controller.toggle()
        else:
            self.player.on_button_down(keycode[1])
            for scene in self.scenes:
                scene.on_button_down(keycode[1])

    def on_key_up(self, keycode):
        self.player.on_button_up(keycode[1])
        for scene in self.scenes:
            scene.on_button_up(keycode[1])

    def on_update(self):
        time = self.globals.audio_controller.get_time() # time of song in seconds
        self.globals.on_update()
        # Update every track in every scene
        self.player.on_update(time)
        for scene in self.scenes:
            scene.on_update(time)

        # vfx update
        self.vfx_test.on_update(time)
        self.hit_effect.on_update(time)
        self.anim_group.on_update()


    def on_resize(self, win_size):
        self.sun_room_scene.track.on_resize(win_size)
