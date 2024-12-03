from kivy.graphics.instructions import InstructionGroup
from kivy.graphics import Color, Rectangle, Line

from imslib.kivyparticle import ParticleSystem
from song_data import SongData
from gem_display import GemDisplay, LaundryGemDisplay
from config import SUN_ROOM, LAUNDRY_ROOM, LIVING_ROOM

class Track(InstructionGroup):
    def __init__(self, pos, size, buttons, gem_data, scene_name):
        """
        pos: tuple (x, y) of the lower left corner of the track
        size: tuple (width, height) of the track
        buttons: list of nowbar buttons. Must be InstructionGroup and implement set_pos(), on_button_down(), on_button_up(), on_update()
        scene_name: Scene object that the track belongs to, determines the gem type to create
        """
        super(Track, self).__init__()

        self.gem_data = gem_data
        self.scene_name = scene_name

        # Track line element
        self.pos = pos
        self.size = size

        self.lines = []
        self.line_colors = []

        # Highlight the track boundaries
        self.border_color = Color(hsv=(0, 0, 1), a=0.05)
        self.border = Rectangle()
        self.add(self.border_color)
        self.add(self.border)

        # Nowbar buttons
        self.buttons = buttons
        for i, b in enumerate(self.buttons):
            self.lines.append(Line(width=2))
            self.line_colors.append(Color(1, 1, 1))
            self.add(self.line_colors[-1])
            self.add(self.lines[-1])
            self.add(b)

        # Gems
        self.gems = []
        for gem_info in self.gem_data:
            i, g_lane, key_times = gem_info
            if self.scene_name == LAUNDRY_ROOM:
                gem = LaundryGemDisplay(i, g_lane, key_times)
                gem_ypos = (self.pos[1] + 0.5 * self.size[1]) + 100 * (gem.g_lane - len(self.buttons) // 2)
            else:
                gem = GemDisplay(i, g_lane, key_times)
                gem_ypos = self.pos[1] + self.size[1]/2
            gem_xpos_start = self.pos[0] + self.size[0]
            gem_xpos_end = self.pos[0]
            
            gem.set_key_pos(gem_xpos_start, gem_xpos_end, gem_ypos)
            
            # if scene_name == SUN_ROOM:
            #     gem = GemDisplay(i, g_lane, key_times, self)
            # elif scene_name == LAUNDRY_ROOM:
            #     gem = LaundryGemDisplay(i, g_lane, key_times, self)
            # elif scene_name == LIVING_ROOM:
            #     gem = GemDisplay(i, g_lane, key_times, self)
            self.gems.append(gem)
            self.add(gem)

        self.on_resize(pos, size)

    def on_resize(self, new_pos, new_size):
        self.pos = new_pos
        self.size = new_size

        self.border.pos = new_pos
        self.border.size = new_size
        
        for gem in self.gems:
            gem_xpos_start = self.pos[0] + self.size[0]
            gem_xpos_end = self.pos[0]
            if self.scene_name == LAUNDRY_ROOM:
                gem_ypos = (self.pos[1] + 0.5 * self.size[1]) + 100 * (len(self.buttons) // 2 - gem.g_lane)
            else:
                gem_ypos = self.pos[1] + self.size[1]/2
            gem.set_key_pos(gem_xpos_start, gem_xpos_end, gem_ypos)

        for i, b in enumerate(self.buttons):
            # Set button position
            x = self.pos[0]
            y = (self.pos[1] + 0.5 * self.size[1]) + 100 * (len(self.buttons) // 2 - i)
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
