from imslib.core import run
from imslib.screen import ScreenManager
from imslib.audio import Audio
from imslib.mixer import Mixer

from audio_controller import AudioController
from menu_screen import MenuScreen
from game_screen import GameScreen
from game_over_screen import GameOverScreen

class Globals():
    def __init__(self):
        self.audio = Audio(2)
        self.mixer = Mixer()
        self.audio.set_generator(self.mixer)
        self.audio_controller = AudioController(self.mixer)

    def on_update(self):
        self.audio.on_update()


if __name__ == "__main__":
    sm = ScreenManager(globals=Globals())

    sm.add_screen(MenuScreen(sm.globals, name='menu'))
    sm.add_screen(GameScreen(sm.globals, name='game'))
    sm.add_screen(GameOverScreen(sm.globals, name='gameover'))

    run(sm)
