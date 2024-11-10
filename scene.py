from track import Track
from button_display import ButtonDisplay
from kivy.core.window import Window
from kivy.graphics import Rectangle

class Scene():
    """
    Class defining a scene's visual/gameplay elements. A scene's subclass determines the layout of the track
    as compared to the scene's given position on the screen.
    Args:
        scene_pos: tuple (x, y) position of the lower left corner of the scene on the curernt GameScreen.
        scene_size: tuple (width, height) of the size of the scene on the game screen.
    """
    def __init__(self, scene_pos, scene_size):
        self.scene_pos = scene_pos
        self.scene_size = scene_size
        # self.track = Track()

    def get_lane(self, button):
        return None
    
    def on_gem_hit(self, gem_idx):
        pass

    def on_gem_pass(self, gem_idx):
        pass

class SunRoom(Scene):
    """
    Class defining the SunRoom scene's visual/gameplay elements.
    
    """
    def __init__(self, scene_pos, scene_size):
        super(SunRoom, self).__init__(scene_pos, scene_size)
        
        scene_xpos, scene_ypos = scene_pos
        scene_width, scene_height = scene_size
        
        # SunRoom background
        self.bg = Rectangle(source='data/images/bg_1-large.png', pos=scene_pos, size=scene_size)
        
        # Hard code track position and buttons
        
        # track_xpos, track_ypos = 100, Window.height/2 - 50 without hard-coded values
        track_xpos, track_ypos = scene_xpos + int(scene_width / 12), scene_ypos + int(scene_height/2) - int(scene_height / 18)
        # track_width = Window.width - 100 without hard-coded values
        track_width = scene_width - int(scene_width / 12)
        # track_height = 400 without hard-coded value
        track_height = int(scene_height / 2.25)
        
        button1 = ButtonDisplay(pos=(0, 0), key='up')
        button2 = ButtonDisplay(pos=(0, 0), key='down')
        button3 = ButtonDisplay(pos=(0, 0), key='left')
        
        self.track = Track((track_xpos, track_ypos), (track_width, track_height), [button1, button2, button3], 'data/annotations/misc_lvl_gems.txt')
                
        def on_key_down(self, keycode, modifiers):
            # If keycode matches with a SunRoom key, do certain behavior
            pass

        def on_key_up(self, keycode):
            pass
        
        def on_update(self):
            # Update SunRoom-related behavior
            pass

        def on_resize(self, win_size):
            self.track.on_resize(win_size)