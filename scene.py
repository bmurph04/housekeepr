from track import Track

class Scene():
    def __init__(self):
        self.track = Track()

    def get_lane(self, button):
        return None
    
    def on_gem_hit(self, gem_idx):
        pass

    def on_gem_pass(self, gem_idx):
        pass