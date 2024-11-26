from config import freeze_length, SUN_ROOM

class AudioCue(object):
    """
    Behavior for playing audio cues for each scene during a level.

    Args:
        cue_data: array of annotation-layer data for each cue.
        play_scene_cue: function that determines what and how the cues are played for the corresponding scene.
    """
    def __init__(self, cue_data, func):
        self.cue_data = cue_data
        self.play_scene_cue = func
        
    def on_update(self, time):
        # Iterate through every line in cue data
        for cue_data_idx, key_times in enumerate(self.cue_data.copy()):
            
            # Don't try to find cues if current time is before the cue
            if time < key_times[0]:
                return
            
            # Get the time windows in which a cue will play once current time reaches window
            key_time_windows = [(key_time, key_time + freeze_length) for key_time in key_times]
            
            # Iterate through each window of time
            for idx, (key_time_start, key_time_end) in enumerate(key_time_windows):
                
                # If current time is within the window, play cue according to the scene it corresponds to
                if key_time_start < time < key_time_end:
                    continue_flag = self.play_scene_cue(idx, key_time_windows)
                    
                    # If cue is still going, pop this key time from the list of key_times for this cue in cue data.
                        # This prevents cue noise from playing multiple times if on_update updates within the same time window
                    if continue_flag:
                        self.cue_data[cue_data_idx].pop(idx)
                    # If cue is done (this is the last key time), remove the cue from cue_data
                    else:
                        self.cue_data.pop(cue_data_idx)