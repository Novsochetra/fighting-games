"""Where things are on the Gallery Roofs, by hand, in pixels from the road's first column (the zone's left
wall is at 272, and what is west of it stands at the end of the field)."""

# the stretches that are still roofed, as (left, right, the row under the cornice, whether its buds stand)
ROOFS = (
    (18, 260, 160, True), (290, 376, 144, False), (400, 434, 136, True), (560, 720, 136, True), (768, 800, 136, True), (800, 880, 152, False),
    (1026, 1166, 144, True), (1202, 1536, 168, True),
)
# the piers that carry them, from under the ridge to the ground: (left, right)
PIERS = ((0, 18), (260, 290), (376, 400), (434, 464), (1008, 1026), (1166, 1202))
# where the carved stones are gone, as (x, y, how far across, how far down)
BROKEN = ((118, 146, 15, 6), (30, 138, 11, 5), (228, 140, 13, 7), (1262, 142, 20, 8), (1330, 156, 13, 5), (1466, 148, 16, 6), (640, 118, 9, 3))
# ridge stones whose face has burst, as (x, how wide)
BURST = ((49, 17), (330, 10), (596, 20), (842, 13), (1128, 18), (1326, 12))
# as (x, the row it is rooted on, how tall)
GRASS = ((112, 152, 5), (126, 152, 4), (30, 143, 4), (234, 147, 5), (1254, 150, 6), (1276, 150, 4), (1332, 161, 4), (86, 160, 3), (1300, 168, 4), (1100, 122, 3))
LICHENS = ((66, 136, 7), (178, 148, 6), (318, 134, 5), (676, 117, 5), (1092, 124, 5), (1228, 138, 6), (1392, 150, 6), (990, 152, 7), (958, 174, 5))
WARMER = ((56, 192, 24), (300, 214, 22), (952, 180, 24), (1240, 200, 24), (1400, 200, 22))
CRACKS = ((20, 176, 22, 0.5), (448, 150, 28, -0.4), (992, 156, 26, 0.5), (1244, 184, 24, -0.5))
# a blind window: (x, y, how wide, how tall, which bar is broken)
WINDOWS = ((1216, 178, 30, 29, 1),)
MOSS = ((66, 198, 18, 5), (280, 200, 16, 5), (946, 196, 20, 6), (1204, 214, 18, 5), (1390, 206, 18, 5))
# as (x, how long, how thick)
ROOTS = ((40, 9, 1), (306, 15, 2), (352, 14, 1), (420, 19, 2), (588, 9, 2), (664, 9, 1), (706, 8, 1), (826, 9, 1), (1060, 16, 2), (1112, 15, 3), (1146, 13, 1), (1296, 9, 2), (1350, 8, 1))
