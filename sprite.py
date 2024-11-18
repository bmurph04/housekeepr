from imslib.gfxutil import CRectangle

from kivy.graphics.instructions import InstructionGroup
from kivy.core.window import Window

from os import listdir
from os.path import isfile, join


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
        self.frame = 0

        self.pos = pos
        self.size = size
        self.fps = fps

        self.sprite = CRectangle(cpos=self.pos, csize=self.size, source=self.frames[self.frame])
        self.add(self.sprite)

    def on_resize(self, win_size):
        pass

    def on_update(self, now_time):
        # example: 
        # 10fps, 28 frame animation
        # loops at time== 2.8

        # 8 fps, 28 frame animation
        # loops at time 28/8 == 3.5

        #TODO: loop things, or not
        self.frame = int((now_time * self.fps)) % len(self.frames)
        self.sprite.source = self.frames[self.frame]


