from imslib.screen import Screen

from imslib.gfxutil import CLabelRect, CRectangle
from kivy.graphics import Line
from kivy.core.window import Window
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy import metrics


class MenuScreen(Screen):
    def __init__(self, globals, **kwargs):
        super(MenuScreen, self).__init__(always_update=False, **kwargs)

        self.logo = CRectangle(csize=(668, 368), source="./data/images/housekeepr-logo1.png") 
        self.info = CLabelRect(cpos=(0,0), text="")

        self.font_sz = metrics.dp(20)
        self.button_sz = metrics.dp(60)
        self.button_play = Button(
            text='Play',
            font_size=self.font_sz,
            size=(self.button_sz * 4, self.button_sz),
        )
        self.button_play.bind(on_release=lambda x: self.switch_to("game"))

        self.canvas.add(self.logo)
        self.canvas.add(self.info)
        self.add_widget(self.button_play)

        self.on_resize((Window.width, Window.height))

    def on_key_down(self, keycode, modifiers):
        pass

    def on_key_up(self, keycode):
        pass

    def on_update(self):
        pass

    def on_resize(self, win_size):
        self.button_play.pos = (Window.width/2 - self.button_sz * 2, Window.height/2 - 150)
        self.logo.cpos = (Window.width/2, Window.height/2 + 150)
        self.info.cpos = (Window.width/2, Window.height/2 + 150)
