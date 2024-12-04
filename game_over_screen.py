from imslib.screen import Screen

from imslib.gfxutil import CLabelRect, CRectangle
from kivy.graphics import Line, Color
from kivy.core.window import Window
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy import metrics


class GameOverScreen(Screen):
    def __init__(self, globals, level_name, **kwargs):
        super(GameOverScreen, self).__init__(always_update=False, **kwargs)
        self.level_name = level_name
        self.info = CLabelRect(cpos=(0,0), text="YOU LOST", font_size = 42, font_name = "data/fonts/OptimusPrincepsSemiBold.ttf")
        self.infobg = CRectangle(cpos=(Window.width/2, Window.height*0.8), csize=(Window.width, 800), source="./data/images/textbg.png") 
        translucent = Color(0, 0, 0)
        translucent.a = 0.7
        self.background = CRectangle(cpos=(Window.width/2, Window.height/2), csize=(Window.width, Window.height), source="./data/images/bg_lose.png") 

        self.font_sz = metrics.dp(40)
        self.button_sz = metrics.dp(100)
        self.button_restart = Button(
            text='Restart',
            font_size=self.font_sz,
            size=(self.button_sz * 4, self.button_sz),
            background_color=[0.4, 0.4, 0.4, 1],
            font_name="data/fonts/PixelifySans-VariableFont_wght.ttf"
        )
        self.button_restart.bind(on_release=lambda x: self.switch_to(self.level_name))
        self.button_menu = Button(
            text='Menu',
            font_size=self.font_sz,
            size=(self.button_sz * 4, self.button_sz),
            background_color=[0.4, 0.4, 0.4, 1],
            font_name="data/fonts/PixelifySans-VariableFont_wght.ttf"
        )
        self.button_menu.bind(on_release=lambda x: self.switch_to("menu"))

        self.canvas.add(self.background)
        self.canvas.add(translucent)
        self.canvas.add(self.infobg)
        self.canvas.add(Color(0.8, 0.1, 0.1))
        self.canvas.add(self.info)
        self.add_widget(self.button_restart)
        self.add_widget(self.button_menu)

        self.on_resize((Window.width, Window.height))

    def on_key_down(self, keycode, modifiers):
        pass

    def on_key_up(self, keycode):
        pass

    def on_update(self):
        pass

    def on_resize(self, win_size):
        self.button_restart.pos = (Window.width*0.78 - self.button_sz * 2, Window.height*0.05)
        self.button_menu.pos = (Window.width*0.22 - self.button_sz * 2, Window.height*0.05)
        self.info.cpos = (Window.width/2, Window.height*0.8)
        self.infobg.cpos = (Window.width/2, Window.height*0.8)
        self.infobg.csize = (Window.width, 800)
        if (Window.width / Window.height) > 1.67:
            self.background.cpos = (Window.width/2, Window.height/2)
            self.background.csize = (Window.width, Window.width*0.6)
        else:
            self.background.cpos = (Window.width/2, Window.height/2)
            self.background.csize = (Window.height*1.67, Window.height)
