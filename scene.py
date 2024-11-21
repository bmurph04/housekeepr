from track import Track
from button_display import ButtonDisplay
from kivy.core.window import Window
from kivy.graphics import Rectangle

from audio_cue import AudioCue
from sprite import Sprite
from config import SUN_ROOM, LAUNDRY_ROOM, LIVING_ROOM

class Scene():
    """
    Class defining a scene's visual/gameplay elements. A scene's subclass determines the layout of the track
    as compared to the scene's given position on the screen.
    Args:
        scene_pos: tuple (x, y) position of the lower left corner of the scene on the curernt GameScreen.
        scene_size: tuple (width, height) of the size of the scene on the game screen.
    """
    def __init__(self, scene_pos, scene_size, audio_ctrl):
        self.scene_pos = scene_pos
        self.scene_size = scene_size
        self.audio_ctrl = audio_ctrl
        self.track = None # Defined within each scene subclass

    def transform_lane(self, lane):
        """
        Given a mapped gem lane, return a new lane based on this scene's gem transformation
        """
        return lane

    def get_lane_from_button(self, button):
        """
        Given an input button, return the lane associated with it or None
        """
        return None

    def on_gem_hit(self, gem_idx, note_ps):
        pass

    def on_gem_pass(self, gem_idx):
        pass

    def on_button_down(self, button):
        pass

    def on_button_up(self, button):
        pass

    def on_update(self, time):
        pass

    def on_resize(self, win_size):
        pass


class SunRoom(Scene):
    """
    Class defining the SunRoom scene's visual/gameplay elements.

    """
    def __init__(self, scene_pos, scene_size, song_data, audio_ctrl):
        super(SunRoom, self).__init__(scene_pos, scene_size, audio_ctrl)

        self.song_data = song_data
        self.gem_data = self.song_data.get_gem_data_for_scene(SUN_ROOM)
        self.cue_data = self.song_data.get_cue_data_for_scene(SUN_ROOM)
    
        self.scene_xpos, self.scene_ypos = scene_pos
        self.scene_width, self.scene_height = scene_size

        crop_amnt = 0.25
        self.bg = Rectangle(
            source='data/images/bg_1-large.png',
            #tex_coords=[0, 1.0 - crop_amnt, 1.0, 1.0 - crop_amnt, 1.0, crop_amnt, 0, crop_amnt],
        )

        self.button = ButtonDisplay(pos=(0, 0), key='spacebar')
        self.button_state = 0
        self.button.color.rgb = (1.0, 0.0, 0.0)
        self.spacebar_pressed = False

        self.track = Track(
            (0, 0),
            (0, 0),
            [self.button],
            self.song_data.gem_data, # Pass in gem data from song_data
            scene_name=SUN_ROOM
        )
        
        # SunRoom cues
        self.audio_cues = AudioCue(self.cue_data, self.audio_ctrl, func=self.sun_room_cue)

        self.on_resize(scene_pos, scene_size)

    def sun_room_cue(self, idx, key_time_windows):
        # If at the last key_time, which is the hit cue, play hit noise
        if idx == len(key_time_windows) - 1:
            self.audio_ctrl.play_audio_cue('data/audio/C5-tone.wav')
            return False # Cue is over, continue_flag = False
        # Otherwise play bubble noise
        else:
            self.audio_ctrl.play_audio_cue('data/audio/C4-tone.wav')
            return True # Cue is still going, continue_flag = True

    def transform_lane(self, lane):
        return lane

    def get_lane_from_button(self, button):
        if button == 'spacebar':
            self.spacebar_pressed = True
            return self.button_state
        return None

    def on_gem_hit(self, gem_idx, fx: Sprite):
        gem = self.track.gems[gem_idx]
        gem.on_hit()
        # fx.emitter_x = self.button.pos[0]
        # fx.emitter_y = self.button.pos[1]
        # fx.start(duration=0.05)

        # need to set fx position
        fx.set_pos(self.track.buttons[0].pos)
        fx.play()


    def on_gem_pass(self, gem_idx):
        self.track.gems[gem_idx].on_pass()

    def on_button_down(self, button):
        if self.spacebar_pressed == True:
            pass # Don't change color if spacebar is pressed
        elif button == 'up':
            self.button_state = 0
            self.button.color.rgb = (0.0, 0.0, 1.0)
        elif button == 'right':
            self.button_state = 1
            self.button.color.rgb = (0.0, 1.0, 0.0)
        elif button == 'down':
            self.button_state = 2
            self.button.color.rgb = (1.0, 0.0, 0.0)
        elif button == 'left':
            self.button_state = 3
            self.button.color.rgb = (1.0, 1.0, 0.0)
        self.track.on_button_down(button)

    def on_button_up(self, button):
        if button == 'spacebar':
            self.spacebar_pressed = False
        self.track.on_button_up(button)

    def on_update(self, time):
        self.track.on_update(time)
        self.audio_cues.on_update(time)

    def on_resize(self, new_pos, new_size):
        self.scene_xpos, self.scene_ypos = new_pos
        self.scene_width, self.scene_height = new_size

        self.bg.pos = (self.scene_xpos, self.scene_ypos)
        self.bg.size = (self.scene_width, self.scene_height)

        # track_xpos, track_ypos = 100, Window.height/2 - 50 without hard-coded values
        track_xpos, track_ypos = self.scene_xpos + int(self.scene_width / 12), self.scene_ypos + int(self.scene_height/2) - int(self.scene_height / 18)
        # track_width = Window.width - 100 without hard-coded values
        track_width = self.scene_width - 2 * int(self.scene_width / 12)
        # track_height = 400 without hard-coded value
        track_height = int(self.scene_height / 2.25)

        self.track.on_resize((track_xpos, track_ypos), (track_width, track_height))

class LaundryRoom(Scene):
    """
    Class defining the LaundryRoom scene's visual/gameplay elements.

    """
    def __init__(self, scene_pos, scene_size, song_data, audio_ctrl):
        super(LaundryRoom, self).__init__(scene_pos, scene_size, audio_ctrl)
        
        # LaundryRoom song data
        self.song_data = song_data
        self.gem_data = self.song_data.get_gem_data_for_scene(LAUNDRY_ROOM)
        self.cue_data = self.song_data.get_cue_data_for_scene(LAUNDRY_ROOM)
    
        self.scene_xpos, self.scene_ypos = scene_pos
        self.scene_width, self.scene_height = scene_size

        # LaundryRoom background
        self.bg = Rectangle(source='data/images/laundry_temp.png', pos=(self.scene_xpos, self.scene_ypos), size=(self.scene_width, self.scene_height))

        # LaundryRoom track

        # track_xpos, track_ypos = 100, Window.height/2 - 50 without hard-coded values
        track_xpos, track_ypos = self.scene_xpos + int(self.scene_width / 12), self.scene_ypos + int(self.scene_height/2) - int(self.scene_height / 18)
        # track_width = Window.width - 100 without hard-coded values
        track_width = self.scene_width - 2 * int(self.scene_width / 12)
        # track_height = 400 without hard-coded value
        track_height = int(self.scene_height / 2.25)

        # LaundryRoom track button
        self.button = ButtonDisplay(pos=(0, 0), key='spacebar')
        self.button_state = 0
        self.button.color.rgb = (1.0, 0.0, 0.0)
        self.spacebar_pressed = False

        self.track = Track(
            (track_xpos, track_ypos),
            (track_width, track_height),
            [self.button],
            self.song_data.gem_data, # Pass in gem data from song_data
            scene_name=LAUNDRY_ROOM
        )
        
        # LaundryRoom cues
        self.audio_cues = AudioCue(self.cue_data, self.audio_ctrl, func=self.laundry_room_cue)

    def laundry_room_cue(self, idx, key_time_windows):
        # Only one key-time, play audio cue based on what number should be said
        self.audio_ctrl.play_audio_cue('data/audio/C5-tone.wav')
        return False

    
    def transform_lane(self, lane):
        return lane

    def get_lane_from_button(self, button):
        if button == 'spacebar':
            self.spacebar_pressed = True
            return self.button_state

    def on_button_down(self, button):
        if self.spacebar_pressed == True:
            pass # Don't change color if spacebar is pressed
        elif button == 'up':
            self.button_state = 0
            self.button.color.rgb = (0.0, 0.0, 1.0)
        elif button == 'right':
            self.button_state = 1
            self.button.color.rgb = (0.0, 1.0, 0.0)
        elif button == 'down':
            self.button_state = 2
            self.button.color.rgb = (1.0, 0.0, 0.0)
        elif button == 'left':
            self.button_state = 3
            self.button.color.rgb = (1.0, 1.0, 0.0)
        self.track.on_button_down(button)

    def on_button_up(self, button):
        if button == 'spacebar':
            self.spacebar_pressed = False
        self.track.on_button_up(button)

    def on_update(self, time):
        self.track.on_update(time)
        self.audio_cues.on_update(time)

    def on_resize(self, new_pos, new_size):
        self.scene_xpos, self.scene_ypos = new_pos
        self.scene_width, self.scene_height = new_size

        self.bg.pos = (self.scene_xpos, self.scene_ypos)
        self.bg.size = (self.scene_width, self.scene_height)

        # track_xpos, track_ypos = 100, Window.height/2 - 50 without hard-coded values
        track_xpos, track_ypos = self.scene_xpos + int(self.scene_width / 12), self.scene_ypos + int(self.scene_height/2) - int(self.scene_height / 18)
        # track_width = Window.width - 100 without hard-coded values
        track_width = self.scene_width - 2 * int(self.scene_width / 12)
        # track_height = 400 without hard-coded value
        track_height = int(self.scene_height / 2.25)

        self.track.on_resize((track_xpos, track_ypos), (track_width, track_height))

class LivingRoom(Scene):
    """
    Class defining the LivingRoom scene's visual/gameplay elements.

    """
    def __init__(self, scene_pos, scene_size, song_data, audio_ctrl):
        super(LivingRoom, self).__init__(scene_pos, scene_size, audio_ctrl)

        self.song_data = song_data
        self.gem_data = self.song_data.get_gem_data_for_scene(LIVING_ROOM)
        self.cue_data = self.song_data.get_cue_data_for_scene(LIVING_ROOM)
    
        self.scene_xpos, self.scene_ypos = scene_pos
        self.scene_width, self.scene_height = scene_size

        crop_amnt = 0.25
        self.bg = Rectangle(
            source='data/images/living_room_temp.png',
            #tex_coords=[0, 1.0 - crop_amnt, 1.0, 1.0 - crop_amnt, 1.0, crop_amnt, 0, crop_amnt],
        )

        self.button = ButtonDisplay(pos=(0, 0), key='spacebar')
        self.button_state = 0
        self.button.color.rgb = (1.0, 0.0, 0.0)
        self.spacebar_pressed = False

        self.track = Track(
            (0, 0),
            (0, 0),
            [self.button],
            self.song_data.gem_data, # Pass in gem data
            scene_name=LIVING_ROOM
        )

        # LivingRoom cues
        self.audio_cues = AudioCue(self.cue_data, self.audio_ctrl, func=self.living_room_cue)

        self.on_resize(scene_pos, scene_size)

    def living_room_cue(self, idx, key_time_windows):
        # If at the last key_time, which is the hit cue, play hit noise
        if idx == len(key_time_windows) - 1:
            self.audio_ctrl.play_audio_cue('data/audio/C5-tone.wav')
            return False
        # Otherwise play bubble noise
        else:
            self.audio_ctrl.play_audio_cue('data/audio/C4-tone.wav')
            return True
        
    def transform_lane(self, lane):
        return lane
    
    def get_lane_from_button(self, button):
        if button == 'spacebar':
            self.spacebar_pressed = True
            return self.button_state
        return None
    
    def on_gem_hit(self, gem_idx, fx: Sprite):
        gem = self.track.gems[gem_idx]
        gem.on_hit()
        # fx.emitter_x = self.button.pos[0]
        # fx.emitter_y = self.button.pos[1]
        # fx.start(duration=0.05)

        # need to set fx position
        fx.set_pos(self.track.buttons[0].pos)
        fx.play()

    def on_gem_pass(self, gem_idx):
        self.track.gems[gem_idx].on_pass()

    def on_button_down(self, button):
        if self.spacebar_pressed == True:
            pass # Don't change color if spacebar is pressed
        elif button == 'up':
            self.button_state = 0
            self.button.color.rgb = (0.0, 0.0, 1.0)
        elif button == 'right':
            self.button_state = 1
            self.button.color.rgb = (0.0, 1.0, 0.0)
        elif button == 'down':
            self.button_state = 2
            self.button.color.rgb = (1.0, 0.0, 0.0)
        elif button == 'left':
            self.button_state = 3
            self.button.color.rgb = (1.0, 1.0, 0.0)
        self.track.on_button_down(button)
    
    def on_button_up(self, button):
        if button == 'spacebar':
            self.spacebar_pressed = False
        self.track.on_button_up(button)

    def on_update(self, time):
        self.track.on_update(time)
        self.audio_cues.on_update(time)
    
    def on_resize(self, new_pos, new_size):
        self.scene_xpos, self.scene_ypos = new_pos
        self.scene_width, self.scene_height = new_size

        self.bg.pos = (self.scene_xpos, self.scene_ypos)
        self.bg.size = (self.scene_width, self.scene_height)

        # track_xpos, track_ypos = 100, Window.height/2 - 50 without hard-coded values
        track_xpos, track_ypos = self.scene_xpos + int(self.scene_width / 12), self.scene_ypos + int(self.scene_height/2) - int(self.scene_height / 18)
        # track_width = Window.width - 100 without hard-coded values
        track_width = self.scene_width - 2 * int(self.scene_width / 12)
        # track_height = 400 without hard-coded value
        track_height = int(self.scene_height / 2.25)

        self.track.on_resize((track_xpos, track_ypos), (track_width, track_height))