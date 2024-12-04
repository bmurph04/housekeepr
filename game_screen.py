from imslib.core import BaseWidget, run, lookup
from imslib.audio import Audio
from imslib.mixer import Mixer
from imslib.wavegen import WaveGenerator
from imslib.wavesrc import WaveBuffer, WaveFile
from imslib.gfxutil import topleft_label, resize_topleft_label, CLabelRect, CEllipse, CRectangle, KFAnim, AnimGroup
from imslib.kivyparticle import ParticleSystem
from imslib.screen import Screen

from kivy.graphics import Color, Line
from kivy.core.window import Window
from kivy.uix.label import Label

from config import trash_limit, lane_to_color
from audio_controller import AudioController
from track import Track
from player import Player
from song_data import SongData

# VFX
from sprite import Sprite
from screen_fx import Vignette, Laser

# Track
# Audio controller
# Screens: Main menu, game screen, end screen
from button_display import ButtonDisplay
from scene_display import SceneDisplay

from beaver import Beaver


class GameScreen(Screen):
    def __init__(self, globals, level_bg_track, level_data, level_scene_timings, **kwargs):
        super(GameScreen, self).__init__(always_update=False, **kwargs)
        self.level_bg_track = level_bg_track
        self.level_data = level_data
        self.level_scene_timings = level_scene_timings
        if 'name' in kwargs:
            self.level_name = kwargs['name']
        self.reset(globals)

    def reset(self, globals):
        globals.audio_controller.reset()
        globals.audio_controller.toggle()
        self.canvas.clear()

        self.game_over = False

        # TODO: Change depending on the level
        # self.scene_display = SceneDisplay(self.misc_lvl_song_data_sun, self.misc_lvl_song_data_laundry, self.misc_lvl_song_data_living, globals.audio_controller)
        self.scene_display = SceneDisplay(self.level_name, self.level_data, globals.audio_controller, self.level_scene_timings)
        self.canvas.add(self.scene_display)

        self.beaver = Beaver((Window.width/16 - 40, Window.height/1.5), (160, 160))
        self.canvas.add(self.beaver)

        if self.name == 'lofi':
            self.instructions_text = CLabelRect(cpos=(0,0), text="Use the arrow keys to change the color of bober's prism\nPress the spacebar according to the high pitched audio cue", font_name="data/fonts/PixelifySans-VariableFont_wght.ttf")
        elif self.name == 'epiano':
            self.instructions_text = CLabelRect(cpos=(0,0), text="Press the arrow keys to fold laundry\nEach item takes 7 ticks to reach bober", font_name="data/fonts/PixelifySans-VariableFont_wght.ttf")
        elif self.name == 'afx':
            self.instructions_text = CLabelRect(cpos=(0,0), text="Listen carefully to the audio cue\nRepeat the rhythm by pressing the spacebar", font_name="data/fonts/PixelifySans-VariableFont_wght.ttf")
        elif self.name == 'misc':
            self.instructions_text = CLabelRect(cpos=(0,0), text="Use 1, 2, 3 keys to switch between the different rooms!", font_name="data/fonts/PixelifySans-VariableFont_wght.ttf")
        else:
            raise ValueError("Invalid level name")
        self.canvas.add(self.instructions_text)

        self.meter_text = None
        if self.name == 'lofi':
            self.meter_text = CLabelRect(cpos=(0,0), text="Don't let the trash\nmeter fill up!", font_name="data/fonts/PixelifySans-VariableFont_wght.ttf")
            self.canvas.add(self.meter_text)

        self.shadow_color = Color(0.2, 0.2, 0.2, 0.9)
        self.shadow_text = CLabelRect(cpos=(0,0), text="Score", font_size=30, font_name="data/fonts/PixelifySans-VariableFont_wght.ttf")
        self.score_color = Color(1.0, 1.0, 1.0, 0.9)
        self.score_text = CLabelRect(cpos=(0,0), text="Score", font_size=30, font_name="data/fonts/PixelifySans-VariableFont_wght.ttf")
        self.canvas.add(self.shadow_color)
        self.canvas.add(self.shadow_text)
        self.canvas.add(self.score_color)
        self.canvas.add(self.score_text)

        ##### VFX ####
        self.hit_effect = Sprite((Window.width/2, Window.height/2), (320, 320), "vfx_ring", 70, loop=False)
        self.hit_effect.set_pos(self.scene_display.scenes[0].track.buttons[0].pos)

        self.vfx_anim_group = AnimGroup()
        self.vfx_anim_group.add(self.hit_effect)
        self.canvas.add(self.vfx_anim_group)
        ##############

        self.player = Player(globals.audio_controller, self.hit_effect, self.instantiate_screen_fx)
        self.player.set_active_scene(self.scene_display.scenes[0])
        globals.player = self.player

        self.on_resize((Window.width, Window.height))

    def instantiate_screen_fx(self, hit_gem):
        #if self.player.active_scene.name == 

        v_color = None
        if hit_gem.g_lane in lane_to_color:
            v_color = Color(*lane_to_color[hit_gem.g_lane])

        vignette = Vignette(
            (Window.width/2, Window.height/2),
            (Window.width, Window.height),
            color=v_color,
            random_color=v_color is None,
            start_alpha=0.55,
            duration=1.1
        )
        self.vfx_anim_group.add(vignette)

        # TODO: revisit
        current_btn_x, current_btn_y = self.scene_display.scenes[self.scene_display.active_scene].track.buttons[0].pos
        laser = Laser(
            pos=(current_btn_x, Window.height/2),
            size=(100, Window.height),
            color=v_color,
            random_color=v_color is None,
            start_alpha=0.6,
            duration=0.26
        )
        self.vfx_anim_group.add(laser)

    def on_enter(self):
        self.globals.audio_controller.set_bg_track(self.level_bg_track)
        self.reset(self.globals)
        cur_scene = self.scene_display.scenes[self.scene_display.active_scene].name
        if cur_scene == 1:
            self.beaver.setState(5)
        else:
            self.beaver.setState(cur_scene + 1)

    def on_key_down(self, keycode, modifiers):
        if keycode[1] == 'p':
            self.globals.audio_controller.toggle()
            return

        for i, k in enumerate(['1', '2', '3']):
            if keycode[1] == k and i < self.scene_display.num_visible_scenes:
                self.player.set_active_scene(self.scene_display.scenes[i])
                self.scene_display.set_active_scene(i)

                if self.scene_display.scenes[i].name == 0:
                    self.beaver.setState(0)
                if self.scene_display.scenes[i].name == 1:
                    self.beaver.setState(5)
                if self.scene_display.scenes[i].name == 2:
                    self.beaver.setState(2)
                break

        if keycode[1] == 'spacebar':
            self.beaver.hit_gem()

        if keycode[1] == 'up':
            color = 0
            self.globals.audio_controller.color = 0
            self.beaver.change_to_color(color)

        if keycode[1] == 'right':
            color = 1
            self.globals.audio_controller.color = 1
            self.beaver.change_to_color(color)


        if keycode[1] == 'down':
            color = 2
            self.globals.audio_controller.color = 2
            self.beaver.change_to_color(color)

        self.player.on_button_down(keycode[1])
        self.scene_display.on_button_down(keycode[1])

    def on_key_up(self, keycode):
        self.player.on_button_up(keycode[1])
        self.scene_display.on_button_up(keycode[1])

    def on_update(self):
        if self.game_over:
            return

        time = self.globals.audio_controller.get_time() # time of song in seconds
        self.globals.on_update()
        self.player.on_update(time)
        self.scene_display.on_update(time)

        # Check for game over/win
        num_complete = 0
        for scene in self.scene_display.scenes:
            if scene.trash_meter >= trash_limit:
                self.globals.audio_controller.reset()
                self.switch_to(self.name + "_gameover")
                self.game_over = True

            if scene.scene_complete:
                num_complete += 1
        if num_complete == self.scene_display.num_visible_scenes:
            self.switch_to(self.name + "_gamewin")
            self.game_over = True

        # vfx update
        self.vfx_anim_group.on_update()
        self.beaver.on_update()
        # print(self.scene_display.scenes)
        # print(self.scene_display.active_scene)
        current_btn_x, current_btn_y = self.scene_display.scenes[self.scene_display.active_scene].track.buttons[0].pos
        self.beaver.set_pos((current_btn_x - 111, current_btn_y))
        if self.beaver.state == 5:
            self.beaver.set_pos((current_btn_x - 111, current_btn_y - 69))

        self.shadow_text.set_text(f"Score: {self.player.score}")
        self.score_text.set_text(f"Score: {self.player.score}")

    def on_resize(self, win_size):
        self.scene_display.on_resize(win_size)
        
        self.instructions_text.cpos = (Window.width/2, Window.height - Window.height/8)

        if self.meter_text is not None:
            self.meter_text.cpos = (Window.width/13, Window.height/3.5)

        shadow_offset = 2
        self.score_text.cpos = (Window.width/2, 100)
        self.shadow_text.cpos = (
            self.score_text.cpos[0] - shadow_offset,
            self.score_text.cpos[1] - shadow_offset
        )
