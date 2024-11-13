from config import freeze_length, SUN_ROOM

class AudioCue(object):
    """
    Behavior for playing audio cues for each scene during a level.

    Args:
        cue_data: array of annotation-layer data for each cue.
        bubble_cue_audio_path: directory to the audio that should play for when the cue bubbles.
        hit_cue_audio_path: directory to the audio that should play for the hit cue.
    """
    def __init__(self, cue_data, audio_ctrl, bubble_cue_audio_path, hit_cue_audio_path):
        self.cue_data = cue_data
        self.audio_ctrl = audio_ctrl
        self.bubble_cue_audio_path = bubble_cue_audio_path
        self.hit_cue_audio_path = hit_cue_audio_path
        
    def on_update(self, time):
        # Iterate through every line in cue data
        for cue_data_idx, cue_info in enumerate(self.cue_data.copy()):
            cue_scene, key_times = cue_info # Get cue scene and key_times from line
            
            # Don't try to find cues if current time is before the cue
            if time < key_times[0]:
                return
            
            # Get the time windows in which a cue will play once current time reaches window
            key_time_windows = [(key_time, key_time + freeze_length) for key_time in key_times]
            
            # Iterate through each window of time
            for idx, (key_time_start, key_time_end) in enumerate(key_time_windows):
                
                # If current time is within the window, play cue according to the scene it corresponds to
                if key_time_start < time < key_time_end:
                    continue_flag = self.play_scene_cue(cue_scene, idx, key_time_windows)
                    
                    # If cue is still going, pop this key time from the list of key_times for this cue in cue data.
                        # This prevents cue noise from playing multiple times if on_update updates within the same time window
                    if continue_flag:
                        self.cue_data[cue_data_idx][1].pop(idx)
                    # If cue is done (this is the last key time), remove the cue from cue_data
                    else:
                        self.cue_data.pop(cue_data_idx)
                    
                        
    def play_scene_cue(self, scene, idx, key_time_windows):
        # Change audio cue behavior depending on what scene it corresponds to
        match scene:
            case SUN_ROOM:
                # If at the last key_time, which is the hit cue, play hit noise
                if idx == len(key_time_windows) - 1:
                    self.audio_ctrl.play_audio_cue(self.hit_cue_audio_path)
                    return False # Cue is over, continue_flag = False
                # Otherwise play bubble noise
                else:
                    self.audio_ctrl.play_audio_cue(self.bubble_cue_audio_path)
                    return True # Cue is still going, continue_flag = True