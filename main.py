from imslib.core import run
from imslib.screen import ScreenManager
from imslib.audio import Audio
from imslib.mixer import Mixer

from audio_controller import AudioController
from menu_screen import MenuScreen
from game_screen import GameScreen
from game_over_screen import GameOverScreen
from game_win_screen import GameWinScreen
from config import level_data

class Globals():
    def __init__(self):
        self.audio = Audio(2)
        self.mixer = Mixer()
        self.audio.set_generator(self.mixer)
        self.audio_controller = AudioController(self.mixer)
        self.player = None

    def on_update(self):
        self.audio.on_update()


if __name__ == "__main__":
    sm = ScreenManager(globals=Globals())

    sm.add_screen(MenuScreen(sm.globals, name='menu'))
    for level_name, (level_bg_track, level_data, level_scene_timings) in level_data.items():
        sm.add_screen(GameScreen(sm.globals, name=level_name, level_bg_track=level_bg_track, level_data=level_data, level_scene_timings=level_scene_timings))
        sm.add_screen(GameOverScreen(sm.globals, name=level_name +'_gameover', level_name=level_name))
        sm.add_screen(GameWinScreen(sm.globals, name=level_name +'_gamewin', level_name=level_name))

    run(sm)
