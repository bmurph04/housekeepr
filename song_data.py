from gem_display import GemDisplay
from config import SUN_ROOM, LAUNDRY_ROOM

class SongData(object):
    def __init__(self, gems_file, cues_file):
        super(SongData, self).__init__()
        self.gems_file = gems_file
        self.cues_file = cues_file

        gem_lines = open(self.gems_file).readlines()
        self.gem_data = [self.gem_from_line(i, l) for i, l in enumerate(gem_lines)]
        
        cue_lines = open(self.cues_file).readlines()
        self.cue_data = [self.cue_from_line(l) for l in cue_lines]

    def gem_from_line(self, i, line):
        # space separated
        contents = line.strip().split(' ')
        g_lane = int(contents[0])
        key_times = [float(t) for t in contents[1:]]
        return (i, g_lane, key_times)
    
    def cue_from_line(self, line):
        contents = line.strip().split(' ')
        cue_scene = int(contents[0])
        key_times = [float(t) for t in contents[1:]]
        return (cue_scene, key_times)
    
    def get_gem_data_for_scene(self, scene):
        # TODO: return correct data for the given scene
        return self.gem_data
    
    def get_cue_data_for_scene(self, scene):
        cue_data_for_scene = []
        for idx, (cue_scene, key_times) in enumerate(self.cue_data):
            if cue_scene == scene:
                cue_data_for_scene.append(self.cue_data[idx])
        return cue_data_for_scene

    def get_cue_data(self):
        return self.cue_data
    
    # Eventually, each line in gem annotation layer should probably have:
        # scene, lane/color (rotation), key_times (gem bubbling + hit time)
    # gem index i is determined by line
    
    # Eventually, each line in cue annotation layer should probably have:
        # scene, key_times (audio cue times)
    # cue index i is determined by line