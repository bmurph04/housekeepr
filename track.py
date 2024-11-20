from kivy.graphics.instructions import InstructionGroup
from kivy.graphics import Color, Rectangle, Line

from imslib.kivyparticle import ParticleSystem
from song_data import SongData
from gem_display import GemDisplay, LaundryGemDisplay
from config import SUN_ROOM, LAUNDRY_ROOM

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
        
        # Track line element
        self.pos = pos
        self.size = size

        self.x_left = pos[0]
        self.x_length = size[0]
        self.x_right = self.x_left + self.x_length

        self.lines = []
        
        # Highlight the track boundaries
        self.border_color = Color(hsv=(0, 0, 1), a=0.2)
        self.add(self.border_color)
        self.border = Rectangle(pos=pos, size=size)
        self.add(self.border)
         
        # Nowbar buttons
        self.buttons = buttons
        for i, b in enumerate(self.buttons):
            # Set button position
            x = pos[0]
            y = (pos[1] + 0.5 * size[1]) + 100 * (i - len(self.buttons) // 2)
            b.set_pos((x, y))

            # Make line for button
            line = Line(points=(x, y, self.x_right, y), width=2)
            self.add(Color(1,1,1))
            self.lines.append(line)

            self.add(line)         
            self.add(b)

        # Gems
        self.gems = []
        for gem_info in self.gem_data:
            i, g_lane, key_times = gem_info
            if scene_name == SUN_ROOM:
                gem = GemDisplay(i, g_lane, key_times, self)
            elif scene_name == LAUNDRY_ROOM:
                gem = LaundryGemDisplay(i, g_lane, key_times, self)
            else:
                pass # TODO: living room gems
            self.gems.append(gem)
            self.add(gem)
    
    def on_button_down(self, button):
        for b in self.buttons:
            b.on_button_down(button)

    def on_button_up(self, button):
        for b in self.buttons:
            b.on_button_up(button)

    def on_resize(self, win_size):
        pass

    def on_update(self, now_time):
        for b in self.buttons:
            b.on_update()
        for gem in self.gems:
            gem.on_update(now_time)
