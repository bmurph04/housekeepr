import sys, os

from imslib.core import BaseWidget, run, lookup
from imslib.audio import Audio
from imslib.synth import Synth
from imslib.gfxutil import topleft_label, CEllipse, KFAnim, AnimGroup
from imslib.clock import Clock, SimpleTempoMap, AudioScheduler, tick_str, kTicksPerQuarter, quantize_tick_up
from imslib.metro import Metronome
from imslib.gfxutil import topleft_label, CEllipse, CRectangle
from kivy.graphics.instructions import InstructionGroup
from kivy.graphics import Color, Ellipse, Rectangle, Line

import numpy as np
import random

from kivy.core.window import Window

class Vignette(InstructionGroup):
    def __init__(self, pos=(Window.width/2, Window.height/2), size=(Window.width, Window.height), duration=0.4, color=Color(1, 0.5, 0), start_alpha = 0.5, random_color=False):
        super(Vignette, self).__init__()
        
        self.pos = pos
        self.size = size

        if random_color:
            self.color = Color(hsv=(random.random(), 0.6, 1))
        else:
            self.color = color

        self.add(self.color)
        self.alpha = start_alpha
        self.color.a = start_alpha
        self.duration = duration

        self.vignette = CRectangle(cpos=self.pos, csize=self.size, source="data/images/white-vignette.png")
        self.add(self.vignette)

        self.alpha_anim = KFAnim((0, start_alpha), (duration, 0))

        self.time = 0
        self.on_update(0)


    def on_update(self, dt):

        alpha = self.alpha_anim.eval(self.time)
        self.color.a = alpha

        self.time += dt

        if self.time > self.duration:
            return False
        
class Laser(InstructionGroup):
    def __init__(self, pos=(Window.width/12, Window.height/2), size=(100, Window.height), duration=0.4, color=Color(1, 0.5, 0), start_alpha = 0.5, random_color=False):
        super(Laser, self).__init__()
        
        self.pos = pos
        self.size = size
        self.startWidth = size[0]

        if random_color:
            self.color = Color(hsv=(random.random(), 0.6, 1))
        else:
            self.color = color

        self.add(self.color)
        self.alpha = start_alpha
        self.color.a = start_alpha
        self.duration = duration

        self.laser = CRectangle(cpos=self.pos, csize=self.size)
        self.add(self.laser)

        self.alpha_anim = KFAnim((0, start_alpha), (duration, 0))
        self.width_anim = KFAnim((0, self.startWidth), (duration, self.startWidth * 2))

        self.time = 0
        self.on_update(0)


    def on_update(self, dt):

        alpha = self.alpha_anim.eval(self.time)
        self.color.a = alpha

        new_width = (self.width_anim.eval(self.time), self.laser.csize[1])
        self.laser.csize = new_width

        self.time += dt

        if self.time > self.duration:
            return False
