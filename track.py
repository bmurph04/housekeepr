from kivy.graphics.instructions import InstructionGroup
from kivy.graphics import Color, Rectangle, Line

from imslib.kivyparticle import ParticleSystem
from song_data import SongData
from gem_display import GemDisplay

class Track(InstructionGroup):
    def __init__(self, pos, size, buttons, gem_data):
        """
        pos: tuple (x, y) of the lower left corner of the track
        size: tuple (width, height) of the track
        buttons: list of nowbar buttons. Must be InstructionGroup and implement set_pos(), on_button_down(), on_button_up(), on_update()
        """
        super(Track, self).__init__()

        self.gem_data = gem_data

        # Track line element
        self.pos = pos
        self.size = size

        self.lines = []

        # Highlight the track boundaries
        self.border_color = Color(hsv=(0, 0, 1), a=0.05)
        self.border = Rectangle()
        self.add(self.border_color)
        self.add(self.border)

        # Nowbar buttons
        self.buttons = buttons
        for i, b in enumerate(self.buttons):
            line = Line(width=2)
            self.lines.append(line)
            self.add(Color(1, 1, 1))
            self.add(line)
            self.add(b)

        # Gems
        self.gems = []
        for gem_info in self.gem_data:
            i, g_lane, key_times = gem_info
            gem = GemDisplay(i, g_lane, key_times, self) # Create each gem visually from the gem data
            self.gems.append(gem)
            self.add(gem)

        self.on_resize(pos, size)

    def on_resize(self, new_pos, new_size):
        self.pos = new_pos
        self.size = new_size

        self.border.pos = new_pos
        self.border.size = new_size

        for i, b in enumerate(self.buttons):
            # Set button position
            x = self.pos[0]
            y = (self.pos[1] + 0.5 * self.size[1]) + 100 * (i - len(self.buttons) // 2)
            b.set_pos((x, y))

            self.lines[i].points = (x, y, x + self.size[0], y)

    def on_button_down(self, button):
        for b in self.buttons:
            b.on_button_down(button)

    def on_button_up(self, button):
        for b in self.buttons:
            b.on_button_up(button)

    def on_update(self, now_time):
        for b in self.buttons:
            b.on_update()
        for gem in self.gems:
            gem.on_update(now_time)
