"""What the Cave's air is drawn with: its light, its water on the move, its smoke; each picture's name in `fx/`."""
import pd_painted_bats as bats
import pd_zone_cave_air as air
import pd_zone_cave_basin as basin
import pd_zone_cave_damp as damp
import pd_zone_cave_day as day
import pd_zone_cave_foam as foam
import pd_zone_cave_glints as glints
import pd_zone_cave_heap as heap
import pd_zone_cave_light as light
import pd_zone_cave_seep as seep
import pd_zone_cave_storm as storm
import pd_zone_cave_water as water

# each light's image on the flood: its size, its colour and its own seed
GLEAMS = {'fire': ((30, 26), (255, 158, 72), 31), 'candle': ((22, 22), (255, 190, 104), 32),
          'lamp': ((13, 22), (255, 200, 112), 33), 'day': ((26, 18), (190, 212, 216), 34)}

LIGHT = {
    **{f'cave-ripple-{i}': lambda i=i: glints.ripple(i) for i in range(glints.FRAMES)},
    **{f'cave-lobe-{i}': lambda i=i: glints.lobe(i) for i in range(glints.FRAMES)},
    **{f'cave-lull-{i}': lambda i=i: glints.lull(i) for i in range(4)},
    **{f'cave-wet-{i}': lambda i=i: glints.wet(i) for i in range(4)},
    **{f'cave-smoke-{i}': lambda i=i: air.smoke(i) for i in range(12)},
    **{f'cave-moths-{i}': lambda i=i: bats.moths(i) for i in range(12)},
    **{f'cave-incense-{i}': lambda i=i: air.incense(i) for i in range(8)},
    **{f'cave-patch-{i}': lambda i=i: air.patch(i) for i in range(4)},
    **{f'cave-gleam-{name}-{i}': lambda i=i, look=look: air.gleam(*look[:2], i, look[2])
       for name, look in GLEAMS.items() for i in range(4)},
    'cave-shade': light.shade,
    'cave-spill': light.spill,
    'cave-warm': lambda: light.pool(112, 96, light.WARM, 0.5),
    'cave-warm-wide': lambda: light.pool(208, 156, light.WARM, 0.46),
    'cave-cool': lambda: light.pool(96, 20, light.COLD, 0.6),
    'cave-lip': lambda: water.rainwater('lip-12'),
    'cave-fall-0': lambda: water.rainwater('runoff-mid-12-0', 10),
    'cave-fall-1': lambda: water.rainwater('runoff-mid-8-0', 4),
    **{f'cave-froth-{i}': lambda i=i: foam.foam(foam.LARGE, i) for i in range(4)},
    **{f'cave-foam-{i}': lambda i=i: foam.foam(foam.SMALL, i) for i in range(4)},
    **{f'cave-streak-{i}': lambda i=i: seep.streak(i) for i in range(4)},
    **{f'cave-ring-{i}': lambda i=i: foam.ring(i) for i in range(foam.RINGS)},
    **{f'cave-lap-{i}': lambda i=i: damp.lap(i) for i in range(4)},
    **{f'cave-rain-{i}': lambda i=i: storm.rain(i) for i in range(storm.FALLS)},
    **{f'cave-curl-{i}': lambda i=i: storm.curl(i) for i in range(storm.CURLS)},
    **{f'cave-burst-{i}': lambda i=i: storm.burst(i) for i in range(len(storm.BURSTS))},
    'cave-thin': seep.thread,
    'cave-astray': seep.astray,
    'cave-ray': lambda: day.ray((106, 116), 0.5, (6, 34), 6, 0.62, 0.4),
    'cave-beam': lambda: day.ray((176, 150), 0.24, (62, 100), 7, 0.56),
    'cave-beam-low': lambda: day.ray((118, 132), 0.3, (24, 60), 8, 0.74, 0.3),
    'cave-beam-pool': lambda: day.ray((61, 58), 0.49, (3, 9.6), 9, 0.95, 0.25),
    'cave-pool-day': lambda: light.pool(40, 12, light.COLD, 0.95),
    'cave-heap-lit': heap.lit,
    **{f'cave-brim-{i}': lambda i=i: basin.ring(i) for i in range(basin.RINGS)},
    **{f'cave-runs-{i}': lambda i=i: basin.running(i) for i in range(basin.FRAMES)},
    'cave-rope-ray': lambda: day.ray((126, 58), 0.0, (22, 42), 12, 0.34, 0.2),
}
