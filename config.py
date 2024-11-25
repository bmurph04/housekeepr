# configuration parameters:
nowbar_h = 0.2         # height of nowbar from the bottom of screen (as proportion of window height)
nowbar_w_margin = 0.1  # margin on either side of the nowbar (as proportion of window width)
hit_window = 0.1      # time (in seconds) of leeway between when a note is scheduled to hit and when the user is allowed to hit it
beat_marker_len = 0.4  # horizontal length of beat marker (as a proportion of window width)
freeze_length = 0.05   # length of time (in seconds) that the gem freezes for at the priming times
time_span = 0.25        # length of time (in seconds) that the gem takes to travel from the right side of the screen to the nowbar
trash_limit = 30       # maximum amount of trash before losing the game
# (Brendon) time_span probably should change depending on each song's tempo so the gem starts moving on some beat division (e.g. starts moving a 16th note before hit_time)
    # probably should be some proportion of the tempo once we generalize it

SUN_ROOM = 0
LAUNDRY_ROOM = 1
LIVING_ROOM = 2


lane_to_source = {
    0: 'data/images/LightOrb-Blue-smallres.png',
    1: 'data/images/LightOrb-Green-smallres.png',
    2: 'data/images/LightOrb-Red-smallres.png',
    3: 'data/images/LightOrb-Blue-smallres.png'
}
