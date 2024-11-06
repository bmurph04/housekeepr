from imslib.wavegen import WaveGenerator
from imslib.wavesrc import WaveBuffer, WaveFile

class AudioController(object):
    def __init__(self, mixer):
        super(AudioController, self).__init__()

        self.mixer = mixer

        # song
        self.bg_track = WaveGenerator(WaveFile("data/audio/KillerQueen_bg.wav"))
        self.solo_track = WaveGenerator(WaveFile("data/audio/KillerQueen_solo.wav"))
        self.timp = WaveGenerator(WaveFile("data/audio/timp.wav"))
        self.mixer.add(self.bg_track)
        self.mixer.add(self.solo_track)
        self.mixer.add(self.timp)

        # start paused
        self.bg_track.pause()
        self.solo_track.pause()
        self.timp.pause()

    # start / stop the song
    def toggle(self):
        self.bg_track.play_toggle()
        self.solo_track.play_toggle()

    # return current time (in seconds) of song
    def get_time(self):
        return self.bg_track.frame / 44100 # TODO: maybe don't hard code

    # needed to update audio
    def on_update(self):
        return True

    def mute_solo(self):
        self.solo_track.set_gain(0.0)
    
    def unmute_solo(self):
        self.solo_track.set_gain(1.0)
    
    def play_timp(self):
        self.timp = WaveGenerator(WaveFile("../data/timp.wav"))
        self.mixer.add(self.timp)
        self.timp.reset()
        self.timp.play()