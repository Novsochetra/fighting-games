"""The dove, letter by letter (`bm_life_dove.py` has the colours). h and H head, b breast, w and W wing,
d its dark, h and m flight feathers, t and T tail, c and T collar, e eye, k beak, f feet."""

SIT = '''
    .........HH..
    ........Hheh.
    ........Hhhhk
    ........cHb..
    ......WcTcbb.
    ....WWWwcbbB.
    ...WwWWWwbBb.
    ..WwdwWWwbBb.
    .WwwwdwwwBb..
    ddwdwwwwbb...
    mtddwwbbb....
    Tmtt.........
    .Tm..........
'''
# the head drawn in, and pushed forward: the bob of a walking dove
BOB = '''
    .........HH..
    ........Hheh.
    ........Hhhhk
    ......WcTcbB.
    ....WWWwcbbB.
    ...WwWWWwbBb.
    ..WwdwWWwbBb.
    .WwwwdwwwBb..
    ddwdwwwwbb...
    mtddwwbbb....
    Tmtt.........
    .Tm..........
'''
FEET = '''
    f..f.
    .f..f
'''
CROUCH = '''
    ..............
    ....WWW.......
    .WWWwwWWW.HH..
    TtdwwwwwWcheh.
    .TmtddwwwcThhk
    ...TmbbwwbbBb.
    ......bbbbb...
'''
LEAP = '''
    .........HH..
    ........Hheh.
    ........Hhhhk
    .....wwcTcb..
    ....wwwwbbb..
    ...dwwwbbB...
    ..tddwbbb....
    .Tmt.bb......
    .Tm..f.f.....
    .....f..f....
'''
BODY = '''
    ............HH..
    ...........Hheh.
    TmtdwwwWWWcThhhk
    .TmtdwwbbbBcbb..
    .....bbbbBBb....
'''
# the near wing for each beat, its pale flight feathers out at the tip, its root at the shoulder
RAISED = '''
    .hh......
    mhhmm....
    .mhhhm...
    .dmhhhm..
    ..dmhhWW.
    ..ddmhWWW
    ....dmWWW
    .....dwWW
    ......dww
'''
SPREAD = '''
    hhhm........
    dmhhhmm.....
    .ddmhhhmWW..
    ...ddmmhWWWW
    .....dddwwWW
    ........dddw
'''
LEVEL = '''
    hhhm.......
    mhhhhmWW...
    .dmmhhhWWW.
    ...ddmhwWWW
    ......ddwww
'''
LOWERED = '''
    .wWWWW.
    .dwWWWW
    ..dwWWW
    ..dhhWW
    ..dmhhW
    ..dmhhh
    ...dmhh
    ....dmh
    .....dm
'''
DEEP = '''
    wWWWW...
    dwWWWW..
    .dwhWWW.
    ..dmhhW.
    ...dmhhm
    ....dmhh
    ......mh
'''
# folded at the wrist on its way up: the arm rises from the shoulder, the hand still trails
RECOVERED = '''
    ......WWW....
    ...hhWWWWW...
    hhhhmmWWWWW..
    mhmm..dWWWW..
    .m.....dWWWW.
    ........dWWWw
    ........dwWWw
    .........dwWw
    ..........dww
'''
