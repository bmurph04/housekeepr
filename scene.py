from track import Track
from button_display import ButtonDisplay
from kivy.core.window import Window

class Scene():
    """
    Class defining a scene's visual/gameplay elements. A scene's subclass determines the layout of the track
    as compared to the scene's given position on the screen.
    Args:
        scene_pos: tuple (x, y) position of the lower left corner of the scene on the curernt GameScreen.
        scene_width: tuple (width, height) of the size of the scene on the game screen.
    """
    def __init__(self, scene_pos, scene_width):
        self.scene_pos = scene_pos
        self.scene_width = scene_width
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
    def __init__(self, scene_pos, scene_width):
        super(SunRoom, self).__init__(scene_pos, scene_width)
        
        # This would all be removed from GameScreen initialization
        
        # Hard code track position and buttons
        track_xpos, track_ypos = 100, Window.height/2 - 50
        track_width = Window.width - 100
        track_height = 400
        
        button1 = ButtonDisplay(pos=(0, 0), key='up')
        # button2 = ButtonDisplay(pos=(0, 0), key='down')
        # button3 = ButtonDisplay(pos=(0, 0), key='left')
        
        self.track = Track((track_xpos, track_ypos), (track_width, track_height), [button1], 'data/annotations/misc_lvl_gems.txt')
                
        def on_key_down(self, keycode, modifiers):
            pass

        def on_key_up(self, keycode):
            pass
        
        def on_update(self):
            pass

        def on_resize(self, win_size):
            self.track.on_resize(win_size)