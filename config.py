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
    3: 'data/images/paper_temp.png',
    4: 'data/images/jeans.png',
    5: 'data/images/socks.png',
    6: 'data/images/shirt.png',
}

lane_to_color = {
    0: (0.02, 0.5, 0.8),
    1: (0.06, 0.83, 0.12),
    2: (0.83, 0.07, 0.21),
    3: (0.92, 0.79, 0.02)
}

# the order of the rooms in this list determines the order in which they are displayed
level_data = {
    'lofi': ('data/audio/inoffensive-lofi.wav', {
        SUN_ROOM: ('data/annotations/lofi_gems_sun.txt', 'data/annotations/lofi_cues_sun.txt')
    }, None),
    'epiano': ('data/audio/epiano-BS-uncomfortable_mix.wav', {
        LAUNDRY_ROOM: ('data/annotations/epiano_gems_laundry.txt', 'data/annotations/epiano_cues_laundry.txt')
    }, None),
    'afx': ('data/audio/20241114_afxtypebeat.wav', {
        LIVING_ROOM: ('data/annotations/afx_gems_living.txt', 'data/annotations/afx_cues_living.txt'),
        SUN_ROOM: ('data/annotations/afx_gems_sun.txt', 'data/annotations/afx_cues_sun.txt'),
    }, 'data/annotations/afx_scene_timings.txt'),
    'misc': ('data/audio/misc_lvl_v2.wav', {
        SUN_ROOM: ('data/annotations/misc_lvl_gems_sun.txt', 'data/annotations/misc_lvl_cues_sun.txt'),
        LAUNDRY_ROOM: ('data/annotations/misc_lvl_gems_laundry.txt', 'data/annotations/misc_lvl_cues_laundry.txt'),
        LIVING_ROOM: ('data/annotations/misc_lvl_gems_living.txt', 'data/annotations/misc_lvl_cues_living.txt')
        }, 'data/annotations/misc_lvl_scene_timings.txt')
}

hit_fx = {
    SUN_ROOM: 'data/audio/snare1.wav',
    LAUNDRY_ROOM: 'data/audio/dubstep04.wav',
    LIVING_ROOM: 'data/audio/dubstep04.wav'
}
