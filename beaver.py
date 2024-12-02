from imslib.gfxutil import CRectangle

from kivy.graphics.instructions import InstructionGroup
from kivy.core.window import Window

from os import listdir
from os.path import isfile, join
import time

from sprite import Sprite


class Beaver(InstructionGroup):
    def __init__(self, pos, size):
        """
        :size: tuple of (w, h)


        The beaver
        """
        super(Beaver, self).__init__()

        self.states = ["idle", "switch", "sweep", "hit_blue", "hit_green", "hit_red"]
        self.rates = [2, 24, 24, 24, 24]
        self.state = 0 
        # state 0 : idle
        # state 1 : color mirrors
        # state 2 : sweeping
        # state 5 : idle no mirror
                    

        self.pos = pos
        self.size = size

        self.sprite = Sprite(self.pos, self.size, f"beaver_{self.states[self.state]}", self.rates[self.state])
        self.add(self.sprite)

        self.color = 0

        self.time_since_action = time.time()

        self.sprite.play()

    def on_resize(self, win_size):
        pass

    def set_pos(self, pos: "tuple"):
        self.pos = pos
        self.sprite.cpos = self.pos
        self.sprite.set_pos(pos)

    def set_size(self, size: "tuple"):
        self.size = size
        self.sprite.sprite.csize = size

    def hit_gem(self):
        if self.state == 5:
            return
        
        if self.state < 2:
            self.state = 1
            self.sprite.changeAnimFolder("beaver_" + self.states[3:][self.color])
            self.sprite.set_fps(24)
            self.sprite.looping = False
            self.sprite.play()
            self.time_since_action = time.time()
        else:
            self.sprite.changeAnimFolder("beaver_sweep")
            self.sprite.set_fps(30)
            self.sprite.looping = False
            self.sprite.play()
            self.time_since_action = time.time()



    def go_to_idle(self):
        if not self.state == 5:
            self.state = 0
        self.sprite.set_fps(2)
        self.sprite.changeAnimFolder("beaver_idle")
        self.sprite.play()
        self.sprite.looping = True

    def change_to_color(self, color):
        if self.state > 1:
            return
        self.state = 1
        self.time_since_action = time.time()
        if self.color != color:
            self.color = color
            self.sprite.set_fps(24)
            self.sprite.changeAnimFolder("beaver_switch_" + ["blue", "green", "red"][color])
            self.sprite.looping = False
            self.sprite.play()

    def setState(self, state):
        self.state = state

        if state > 1 and not state == 5:
            self.sprite.changeAnimFolder("beaver_sweep")
            self.set_size((320, 320))
        else:
            self.set_size((160, 160))
            self.go_to_idle()

        

    def on_update(self, song_time=0):
        self.sprite.on_update()
        if time.time() - self.time_since_action > 1.69 and self.state == 1:
            self.go_to_idle()

        # laundry offset
        if self.state == 5:
            self.set_pos((self.pos[0], self.pos[1] - 50))
            print("offsetting y pos")



