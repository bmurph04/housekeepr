from imslib.wavegen import WaveGenerator
from imslib.wavesrc import WaveBuffer, WaveFile

class AudioController(object):
    def __init__(self, mixer):
        super(AudioController, self).__init__()

        self.mixer = mixer

        # song
        self.bg_track = WaveGenerator(WaveFile("data/audio/20241114_afxtypebeat.wav"))
        self.miss_fx = WaveGenerator(WaveFile("data/audio/miss_fx.wav"))
        self.mixer.add(self.bg_track)
        self.mixer.add(self.miss_fx)

        # start paused
        self.bg_track.pause()
        self.miss_fx.pause()

    # start / stop the song
    def toggle(self):
        self.bg_track.play_toggle()

    # return current time (in seconds) of song
    def get_time(self):
        return self.bg_track.frame / 44100 # TODO: maybe don't hard code

    # needed to update audio
    def on_update(self):
        return True

    def set_mute(self, mute):
        # TODO
        pass

    def play_miss_fx(self):
        self.miss_fx = WaveGenerator(WaveFile("data/audio/miss_fx.wav"))
        self.mixer.add(self.miss_fx)
        self.miss_fx.reset()
        self.miss_fx.play()
    
    def play_audio_cue(self, path):
        self.bubble_cue = WaveGenerator(WaveFile(path))
        self.mixer.add(self.bubble_cue)
        self.bubble_cue.play()