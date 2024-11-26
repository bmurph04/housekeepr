from imslib.wavegen import WaveGenerator
from imslib.wavesrc import WaveBuffer, WaveFile
import random
import numpy as np

class AudioController(object):
    def __init__(self, mixer):
        super(AudioController, self).__init__()

        self.mixer = mixer
        # song
        self.bg_track = WaveGenerator(WaveFile("data/audio/timp.wav"))
        self.miss_fx = WaveGenerator(WaveFile("data/audio/miss_fx.wav"))
        
    def set_bg_track(self, bg_track_file):
        self.bg_track = WaveGenerator(WaveFile(bg_track_file))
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

    def play_hit_fx(self, color=0):
        # perhaps color can correspond to one of three sounds ?
        self.hit_fx = WaveGenerator(WaveFile(f"data/audio/dubstep0{random.randint(1, 3)}.wav"))
        # self.hit_fx = WaveGenerator(WaveFile(f"data/audio/dubstep0{5}.wav"))
        self.hit_fx.set_gain(0.7)
        self.mixer.add(self.hit_fx)
        self.hit_fx.reset()
        self.hit_fx.play()
    
    def play_audio_cue(self, path, semitone_delta=0):
        self.bubble_cue = WaveGenerator(WaveFile(path))
        self.sample_player = SamplePlayer(self.bubble_cue, self.mixer)
        self.sample_player.play(semitone_delta=semitone_delta)

class SpeedModulator(object):
    def __init__(self, generator, speed = 1.0):
        super(SpeedModulator, self).__init__()
        self.generator = generator
        self.speed = speed

    def set_speed(self, speed):
        self.speed = speed

    def generate(self, num_frames, num_channels):
        frames_to_request = int(num_frames * self.speed)
        original_time_output, continue_flag = self.generator.generate(frames_to_request, num_channels)
        data_by_channel = original_time_output.reshape(-1, num_channels)

        modulated_by_channel = np.zeros((num_frames, num_channels))
        # interp each channel
        for i in range(num_channels):
            x1 = np.arange(0, frames_to_request)
            x2 = np.arange(0, num_frames) * self.speed
            modulated_by_channel[:, i] = np.interp(x2, x1, data_by_channel[:, i])
        
        # re-interleave
        modulated_output = np.empty(num_frames * num_channels)
        for i in range(num_channels):
            modulated_output[i::num_channels] = modulated_by_channel[:, i]
        
        return (modulated_output, continue_flag)


class SamplePlayer(object):
    def __init__(self, wave_buffer, mixer):
        super(SamplePlayer, self).__init__()
        self.wave_buffer = wave_buffer
        self.mixer = mixer

    # play the sample, transposed by semitone_delta semitones (can be + or -)
    def play(self, semitone_delta):
        # calculate the speed factor
        speed_factor = 2 ** (semitone_delta / 12)
        speed_mod = SpeedModulator(self.wave_buffer, speed_factor)
        self.mixer.add(speed_mod)