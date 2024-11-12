from gem_display import GemDisplay

class SongData(object):
    def __init__(self, gems_file, track):
        super(SongData, self).__init__()
        self.track=track
        self.gems_file = gems_file

        gem_lines = open(self.gems_file).readlines()
        self.gems = [self.gem_from_line(i, l) for i, l in enumerate(gem_lines)]

    def gem_from_line(self, i, line):
        # space separated
        contents = line.strip().split(' ')
        g_lane = int(contents[0])
        key_times = [float(t) for t in contents[1:]]
        return GemDisplay(i, g_lane, key_times=key_times, track=self.track)