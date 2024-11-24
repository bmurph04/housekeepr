from imslib.gfxutil import CRectangle

from kivy.graphics.instructions import InstructionGroup
from kivy.core.window import Window
from kivy.graphics import Color

from os import listdir
from os.path import isfile, join
import time


class Sprite(InstructionGroup):
    def __init__(self, pos, size, anim_folder, fps=10, loop=True):
        """
        :size: tuple of (w, h)
        :anim_folder: (string) folder name that contains all the animation files


        Animated visual component. Animation folder required
        """
        super(Sprite, self).__init__()

        self.frames = [f"data/images/animation/{anim_folder}/{f}" for f in listdir(f"data/images/animation/{anim_folder}") if isfile(join(f"data/images/animation/{anim_folder}", f))] #list of file paths
        self.frames.sort()
        self.frame = len(self.frames) - 1

        self.pos = pos
        self.size = size
        self.fps = fps
        self.looping = loop

        self.color = Color(1.0, 1.0, 1.0, 1.0)
        self.sprite = CRectangle(cpos=self.pos, csize=self.size, source=self.frames[self.frame])
        self.add(self.color)
        self.add(self.sprite)

        self.startTime = time.time()

        self.playing = False

    def on_resize(self, win_size):
        pass

    def set_pos(self, pos: "tuple"):
        self.pos = pos
        self.sprite.cpos = self.pos

    def play(self):
        self.frame = 0
        self.startTime = time.time()
        self.playing = True
        

    def on_update(self, song_time):
        if not self.playing:
            return
        # example: 
        # 10fps, 28 frame animation
        # loops at time== 2.8

        # 8 fps, 28 frame animation
        # loops at time 28/8 == 3.5

        #TODO: loop things, or not
        if self.looping:
            self.frame = int(( (time.time() - self.startTime) * self.fps)) % len(self.frames)
        elif self.frame < len(self.frames) - 2:
            self.frame = int(( (time.time() - self.startTime) * self.fps))
        else:
            self.frame = len(self.frames) - 1
        
        self.sprite.source = self.frames[self.frame]


