from gem_display import GemDisplay

class SongData(object):
    def __init__(self, gems_file, cues_file):
        super(SongData, self).__init__()
        self.gems_file = gems_file

        gem_lines = open(self.gems_file).readlines()
        self.gem_data = [self.gem_from_line(i, l) for i, l in enumerate(gem_lines)]

    def gem_from_line(self, i, line):
        # space separated
        contents = line.strip().split(' ')
        g_lane = int(contents[0])
        key_times = [float(t) for t in contents[1:]]
        return (i, g_lane, key_times)
    
    # Eventually, each line in gem annotation layer should probably have:
        # scene, lane/color (rotation), key_times (gem bubbling + hit time)
    # gem index i is determined by line
    
    # Eventually, each line in cue annotation layer should probably have:
        # scene, key_times (audio cue times)
    # cue index i is determined by line