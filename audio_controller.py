from imslib.wavegen import WaveGenerator
from imslib.wavesrc import WaveBuffer, WaveFile
import random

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

    def reset(self):
        self.bg_track.pause()
        self.bg_track.reset()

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
        self.miss_fx.set_gain(0.3)
        self.mixer.add(self.miss_fx)
        self.miss_fx.reset()
        self.miss_fx.play()

    def play_hit_fx(self):
        # perhaps color can correspond to one of three sounds ?
        self.hit_fx = WaveGenerator(WaveFile(f"data/audio/dubstep0{random.randint(1, 6)}.wav"))
        # self.hit_fx = WaveGenerator(WaveFile(f"data/audio/dubstep0{5}.wav"))
        self.hit_fx.set_gain(0.7)
        self.mixer.add(self.hit_fx)
        self.hit_fx.reset()
        self.hit_fx.play()
    
    def play_audio_cue(self, path):
        self.bubble_cue = WaveGenerator(WaveFile(path))
        self.mixer.add(self.bubble_cue)
        self.bubble_cue.play()
