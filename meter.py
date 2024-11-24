from kivy.graphics.instructions import InstructionGroup
from imslib.gfxutil import KFAnim
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle


class Meter(InstructionGroup):
    def __init__(self, pos, size, max_val, init_val, blink_threshold=0.5):
        super(Meter, self).__init__()

        self.pos = pos
        self.size = size
        self.max_val = max_val
        self.val = init_val
        self.blink_threshold = blink_threshold

        self.bg_color = Color(0.3, 0.3, 0.3, 0.8)
        self.bg_rect = Rectangle(pos=pos, size=size)
        self.fg_color = Color(1.0, 0.0, 0.0, 0.8)
        self.fg_rect = Rectangle(pos=pos)

        self.add(self.bg_color)
        self.add(self.bg_rect)
        self.add(self.fg_color)
        self.add(self.fg_rect)
        self.add(Color(1.0, 1.0, 1.0)) # Reset color

        self.color_anim = KFAnim((0.0, 1.0), (1.0, 1.0))

        self.set_value(init_val)

    def set_value(self, val):
        self.val = val

        ratio = max(min(val / self.max_val, 1.0), 0.0)
        if ratio >= self.blink_threshold: # Blink once past threshold
            blink_time = max((1 - ratio) * 4, 0.2)
            self.color_anim = KFAnim((0.0, 0.6), (blink_time, 1.0))
        else:
            self.color_anim = KFAnim((0.0, 1.0), (1.0, 1.0))

        self.fg_rect.size = (self.size[0], self.size[1] * ratio)

    def on_update(self, time):
        # Mod time such that the blink repeats
        # TODO: fix weird anim
        blink_time = self.color_anim.time[-1] * 2
        self.fg_color.a = self.color_anim.eval(time % blink_time)

    def on_resize(self, new_pos, new_size):
        self.pos = new_pos
        self.size = new_size

        self.bg_rect.pos = new_pos
        self.bg_rect.size = new_size
        self.fg_rect.pos = new_pos

        self.set_value(self.val)
