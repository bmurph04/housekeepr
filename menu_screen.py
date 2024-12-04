from imslib.screen import Screen

from imslib.gfxutil import CLabelRect, CRectangle
from kivy.graphics import Line
from kivy.core.window import Window
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy import metrics

from sprite import Sprite


class MenuScreen(Screen):
    def __init__(self, globals, **kwargs):
        super(MenuScreen, self).__init__(always_update=False, **kwargs)

        self.background = Sprite((Window.width/2, Window.height/2), (Window.width, Window.height), "title_movie", fps=24, loop=True)
        self.background.play()
        self.logo = CRectangle(csize=(668, 900), source="./data/images/housekeepr-logo2.png") 
        # self.logo = CRectangle(csize=(668, 900), source="./data/images/housekeepr-logo1.png") 
        self.info = CLabelRect(cpos=(0, 0), 
                               text="listen and react to the audio cues to help bober the beaver clean up the house!", 
                               font_name="data/fonts/PixelifySans-VariableFont_wght.ttf")

        self.font_sz = metrics.dp(20)
        self.button_sz = metrics.dp(60)
        # self.button_play = Button(
        #     text='Play',
        #     font_size=self.font_sz,
        #     size=(self.button_sz * 4, self.button_sz),
        # )
        # self.button_play.bind(on_release=lambda x: self.switch_to("misc"))
        
        self.button_lofi = Button(
            text='Lofi',
            font_size=self.font_sz,
            size=(self.button_sz * 2, self.button_sz),
            background_color=[0.4, 0.4, 0.4, 1],
            font_name="data/fonts/PixelifySans-VariableFont_wght.ttf"
        )
        self.button_lofi.bind(on_release=lambda x: self.switch_to("lofi"))
        
        self.button_epiano = Button(
            text='Epiano',
            font_size=self.font_sz,
            size=(self.button_sz * 2, self.button_sz),
            background_color=[0.4, 0.4, 0.4, 1],
            font_name="data/fonts/PixelifySans-VariableFont_wght.ttf"
        )
        self.button_epiano.bind(on_release=lambda x: self.switch_to("epiano"))
        
        self.button_afx = Button(
            text='Afx',
            font_size=self.font_sz,
            size=(self.button_sz * 2, self.button_sz),
            background_color=[0.4, 0.4, 0.4, 1],
            font_name="data/fonts/PixelifySans-VariableFont_wght.ttf"
        )
        self.button_afx.bind(on_release=lambda x: self.switch_to("afx"))
        
        self.button_misc = Button(
            text='Misc',
            font_size=self.font_sz,
            size=(self.button_sz * 2, self.button_sz),
            background_color=[0.4, 0.4, 0.4, 1],
            font_name="data/fonts/PixelifySans-VariableFont_wght.ttf"
        )
        self.button_misc.bind(on_release=lambda x: self.switch_to("misc"))

        self.canvas.add(self.background)
        self.canvas.add(self.logo)
        self.canvas.add(self.info)
        #self.add_widget(self.button_play)
        
        self.add_widget(self.button_lofi)
        self.add_widget(self.button_epiano)
        self.add_widget(self.button_afx)
        self.add_widget(self.button_misc)

        self.on_resize((Window.width, Window.height))

    def on_key_down(self, keycode, modifiers):
        pass

    def on_key_up(self, keycode):
        pass

    def on_update(self):
        self.background.on_update()

    def on_resize(self, win_size):
        #self.button_play.pos = (Window.width/2 - self.button_sz * 2, Window.height/2 - 150)
        self.button_lofi.pos = (Window.width/2 - self.button_sz * 4, Window.height/2 - 150)
        self.button_epiano.pos = (Window.width/2 - self.button_sz * 2, Window.height/2 - 150)
        self.button_afx.pos = (Window.width/2 + self.button_sz * 0, Window.height/2 - 150)
        self.button_misc.pos = (Window.width/2 + self.button_sz * 2, Window.height/2 - 150)
        self.logo.cpos = (Window.width/2, Window.height/2 + 150)
        self.info.cpos = (Window.width/2, Window.height/2 - 250)
        if (Window.width / Window.height) > 1.67:
            self.background.set_pos((Window.width/2, Window.height/2))
            self.background.set_size((Window.width, Window.width*0.6))
        else:
            self.background.set_pos((Window.width/2, Window.height/2))
            self.background.set_size((Window.height*1.67, Window.height))
            
