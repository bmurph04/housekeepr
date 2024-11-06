from imslib.core import run
from imslib.screen import ScreenManager
from imslib.audio import Audio
from imslib.mixer import Mixer

from audio_controller import AudioController
from game_screen import GameScreen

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

    sm.add_screen(GameScreen(name='game')) # adding globals arg to access it in GameScreen, a little weird

    run(sm)