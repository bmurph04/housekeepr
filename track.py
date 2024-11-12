from kivy.graphics.instructions import InstructionGroup
from kivy.graphics import Color, Rectangle, Line

from imslib.kivyparticle import ParticleSystem
from song_data import SongData

class Track(InstructionGroup):
    def __init__(self, pos, size, buttons, annotations_path):
        """
        pos: tuple (x, y) of the lower left corner of the track
        size: tuple (width, height) of the track
        buttons: list of nowbar buttons. Must be InstructionGroup and implement set_pos(), on_button_down(), on_button_up(), on_update()
        """
        super(Track, self).__init__()
        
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
        self.song_data = SongData(annotations_path, self)
        for gem in self.song_data.gems:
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
