def beat_from_line(line):
    time, beat = line.strip().split('\t')
    return (float(time), int(beat))

def gem_from_line(line):
    time, lane = line.strip().split('\t')
    return (float(time), int(lane))

# Holds data beats
class SongData(object):
    def __init__(self, song_base):
        super(SongData, self).__init__()
        self.beats = []

        beats_file = '../data/Downbeats.txt'
        beat_lines = open(beats_file).readlines()
        gem_lines = open('../data/Gems.txt').readlines()

        self.beats = [beat_from_line(l) for l in beat_lines]
        self.gems = [gem_from_line(l) for l in gem_lines]

    def get_beats(self):
        return self.beats

    def get_gems(self):
        return self.gems