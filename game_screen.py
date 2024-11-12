from imslib.core import BaseWidget, run, lookup
from imslib.audio import Audio
from imslib.mixer import Mixer
from imslib.wavegen import WaveGenerator
from imslib.wavesrc import WaveBuffer, WaveFile
from imslib.gfxutil import topleft_label, resize_topleft_label, CLabelRect, CEllipse, CRectangle
from imslib.kivyparticle import ParticleSystem
from imslib.screen import Screen

from kivy.graphics.instructions import InstructionGroup
from kivy.graphics import Color, Ellipse, Line, Rectangle
from kivy.core.window import Window
from kivy.uix.label import Label

from audio_controller import AudioController
from track import Track
from player import Player

# Track
# Audio controller
# Screens: Main menu, game screen, end screen
    # (Brendon) If we have multiple levels with different combinations of scenes, would each level be a different game screen?
        # If so, should each GameScreen be initialized with Scene subclasses that hold visual/gameplay info? Like GameScreen(SunRoom(scene_pos, annotations), Kitchen(scene_pos, annotations), ...)
from button_display import ButtonDisplay
from scene import SunRoom

class GameScreen(Screen):
    def __init__(self, globals, **kwargs):
        super(GameScreen, self).__init__(always_update=False, **kwargs)

        self.scenes = [] # Initialize list of scenes that appear on this screen

        # Hard code one scene (sun room) for this screen and a corresponding annotations path.
        self.sun_room_scene = SunRoom(scene_pos=(0,0), scene_size=(Window.width, Window.height), annotations_path='data/annotations/misc_lvl_gems.txt')
        self.scenes.append(self.sun_room_scene)

        # TODO: figure this out
        self.song_data = self.sun_room_scene.track.song_data

        self.note_ps = ParticleSystem("data/particles/stars.pex")
        self.player = Player(self.song_data, globals.audio_controller, self.note_ps)
        self.player.set_active_scene(self.sun_room_scene)

        # Add each scene initialized to the canvas
        for scene in self.scenes:
            self.canvas.add(scene.bg)
            self.canvas.add(scene.track)

        self.add_widget(self.note_ps)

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

    def on_resize(self, win_size):
        self.sun_room_scene.track.on_resize(win_size)
