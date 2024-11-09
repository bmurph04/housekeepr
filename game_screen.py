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

# Track
# Audio controller
# Screens: Main menu, game screen, end screen

from button_display import ButtonDisplay

class GameScreen(Screen):
    def __init__(self, **kwargs):
        super(GameScreen, self).__init__(always_update=False, **kwargs)
        # Hard code each track
        track_xpos, track_ypos = 100, Window.height/2 - 50
        track_width = Window.width - 100
        track_height = 400
        
        # Hard code screen background
        self.canvas.add(Rectangle(source='data/images/bg_1-large.png', pos=(0,0), size=(Window.width, Window.height)))

        # visual track 
        button1 = ButtonDisplay(pos=(0, 0), key='up')
        button2 = ButtonDisplay(pos=(0, 0), key='down')
        button3 = ButtonDisplay(pos=(0, 0), key='left')
        self.track = Track((track_xpos, track_ypos), (track_width, track_height), [button1, button2, button3], 'data/annotations/misc_lvl_gems.txt')

        self.canvas.add(self.track)

    def on_key_down(self, keycode, modifiers):
        if keycode[1] == 'p':
            self.globals.audio_controller.toggle()
        else:
            self.track.on_button_down(keycode[1])

    def on_key_up(self, keycode):
        self.track.on_button_up(keycode[1])

    def on_update(self):
        time = self.globals.audio_controller.get_time() # time of song in seconds
        self.globals.on_update()
        self.track.on_update(time)

    def on_resize(self, win_size):
        self.track.on_resize(win_size)
