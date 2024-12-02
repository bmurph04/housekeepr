from config import SUN_ROOM, LAUNDRY_ROOM, LIVING_ROOM

class SceneTiming(object):
    """
    Behavior for timing the scene transitions in a level.

    Args:
        scene_timings: array of scene timing data.
        update_visible_scenes: function that updates the number of visible scenes.
    """
    def __init__(self, scene_timings_path, func):
        self.scene_timings = scene_timings_path
        self.update_visible_scenes = func
        self.time = 0
        self.transition_time = 0
        self.scenes = []
        self.num_visible_scenes = 0

        scene_timings_lines = open(self.scene_timings).readlines()
        self.scene_timings = [self.timing_from_line(l) for l in scene_timings_lines]
        for scene, _ in self.scene_timings:
            if scene == SUN_ROOM:
                self.scenes.append(SUN_ROOM)
            elif scene == LAUNDRY_ROOM:
                self.scenes.append(LAUNDRY_ROOM)
            elif scene == LIVING_ROOM:
                self.scenes.append(LIVING_ROOM)
            else:
                raise NameError(f"scene {scene} does not exist in config")

    def timing_from_line(self, line):
        contents = line.strip().split(' ')
        scene = int(contents[0])
        key_times = [(float(contents[i]), float(contents[i+1])) for i in range(1, len(contents), 2)]
        return (scene, key_times)

    def on_update(self, time):
        self.time = time
        target_visible_scenes = 0
        for scene, key_times in self.scene_timings:
            for start_time, end_time in key_times:
                if start_time < time < end_time:
                    target_visible_scenes = self.scenes.index(scene) + 1
                    break
        
        if target_visible_scenes != self.num_visible_scenes:
            self.num_visible_scenes = target_visible_scenes
            self.update_visible_scenes(target_visible_scenes)
