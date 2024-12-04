from imslib.screen import Screen

from imslib.gfxutil import CLabelRect, CRectangle
from kivy.graphics import Line, Color
from kivy.core.window import Window
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy import metrics

import random
import time
import math


class GameWinScreen(Screen):
    def __init__(self, globals, level_name, **kwargs):
        super(GameWinScreen, self).__init__(always_update=False, **kwargs)
        self.globals = globals
        self.level_name = level_name
        self.info = CLabelRect(cpos=(0,0), text="You Win!", font_size=50, font_name="data/fonts/PixelifySans-VariableFont_wght.ttf")
        self.score = CLabelRect(cpos=(0,0), text="Score", font_size=42, font_name="data/fonts/PixelifySans-VariableFont_wght.ttf")
        self.background = CRectangle(cpos=(Window.width/2, Window.height/2), csize=(Window.width, Window.height), source="./data/images/bg_win.png") 

        self.font_sz = metrics.dp(40)
        self.button_sz = metrics.dp(100)
        self.button_restart = Button(
            text='Restart',
            font_size=self.font_sz,
            size=(self.button_sz * 4, self.button_sz),
            background_color=[0.4, 0.4, 0.4, 1],
            font_name="data/fonts/PixelifySans-VariableFont_wght.ttf"
        )
        self.button_restart.bind(on_release=lambda x: self.switch_screen(self.level_name))
        self.button_menu = Button(
            text='Menu',
            font_size=self.font_sz,
            size=(self.button_sz * 4, self.button_sz),
            background_color=[0.4, 0.4, 0.4, 1],
            font_name="data/fonts/PixelifySans-VariableFont_wght.ttf"
        )
        self.button_menu.bind(on_release=lambda x: self.switch_screen("menu"))

        self.canvas.add(self.background)
        self.canvas.add(self.info)
        self.canvas.add(self.score)
        self.add_widget(self.button_restart)
        self.add_widget(self.button_menu)

        self.on_resize((Window.width, Window.height))
    
    def switch_screen(self, screen_name):
        self.globals.audio_controller.reset()
        self.switch_to(screen_name)

    def on_key_down(self, keycode, modifiers):
        pass

    def on_key_up(self, keycode):
        pass

    def on_update(self):
        self.score.set_text(f"Final Score: {self.globals.player.score}")
        self.info.cpos = (Window.width/2 + 60*math.cos(1.4*time.time()), Window.height/2 + 400 + 12*math.cos(7*time.time()))
        self.background.cpos = (Window.width/2 - 14*math.sin(20*time.time()), Window.height/2 - 12*math.sin(24*time.time()))
        self.globals.on_update()

    def on_resize(self, win_size):
        self.button_restart.pos = (Window.width/2 - self.button_sz * 2, Window.height/2)
        self.button_menu.pos = (Window.width/2 - self.button_sz * 2, Window.height/2 - self.button_sz)
        self.info.cpos = (Window.width/2, Window.height/2 + 400)
        self.score.cpos = (Window.width/2, Window.height/2 + 300)
        if (Window.width / Window.height) > 1.67:
            self.background.csize = (1.1*Window.width, Window.width*0.6)
        else:
            self.background.csize = (1.1*Window.height*1.67, Window.height)
