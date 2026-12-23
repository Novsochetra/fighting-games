"""The Pole Vaulter's head drawn by hand, one for every way he looks, and the two ends of the krama tied
behind it, which follow a beat later than he moves. His eye is two pixels, white before dark."""
KEY = dict(
    k='line', s='sheen', r='red', w='white', d='skin_shade', m='skin_mid', o='skin', n='skin_dark', b='blue_dark', u='blue',
    v='wrap_shade',
)

# in profile, his crop ragged at the crown and over his brow, chin at the last row
AHEAD = '''
...k.kk..kk...
..kkskkkskkkk.
.ksskskkkkkkkk
.kskkkkkkkskk.
.rrwrrwrrwrrk.
.wrrwrrwrrwr..
.kkskkkkddddk.
.kkdokookkko..
..kdnoooowko..
..ndooooooooo.
..nmooooooooo.
...mmoooookk..
....mmmoooo...
'''
# the same head tipped back, his eye shut on the pain and his teeth together
SHUT = '''
..k.kk..kk....
.kkskkkskkkk..
.ksskskkkkkkkk
.kskkkkkkwrrk.
.kskkrwrrrwrk.
.rrwrrwrrdddk.
.wrrwkkddkkk..
.kksdooooooo..
..kkdoookkkoo.
..ndooooooooo.
..nmoooooooo..
...nmookwwwo..
...nmmoookk...
....nmmmooo...
'''
# thrown back by a blow: his crop falls over the krama on to his brow, his eye shut, his mouth open
BACK = '''
........k.kk...
.....k.kskkkkk.
....kkskkkkkkkk
...kskskkkkrkk.
.kkskkkkrwwrdkk
..kskkkrrwrddo..
.kskkkrwrrkokkoo
kkkkkwwrrkkoooooo
.kskkrrwkdoooomm
.kkkrwrkkookkoo
..kkrrkkdooknno
...k.kkkndoooooo
........nndooomm.
.........nmmmm..
'''
# half way over from that, his face to the sky
TOSSED = '''
.......k.kk.....
....k.kkskkkk...
.....kskkkkkkkk.
...kskskkkrkkkk.
..kkskkkrwrdkoo..
...kskkrwwrdokoo.
.kkskkkrrwrokoooo
..kkkkrwrrkkooom.
..kskrwwkkooookko
.kkskrrwrkkoooknno
..kkrwrkkdooooooo
.k.krrwkkddooooooo
...k.rkkkkndooomm.
.........knndmmm..
'''
# and nearly on his back: the bump of his nose on top, his mouth open upwards
TILTED = '''
.....k.kk........
...k.kskkk.......
..kkskkkkkk.oo...
...kskkkrrkdooo..
.kkskkkrwrdoooo..
..kskkkrwwoookkoo
.kskkkrrrokkoknooo
kkkskkwwrooooknoom
..kskkrrwooooooom.
.kkkkkwrkkdoooomm.
..kskrrwkkndooomm.
.k.kkkrwkkknmmmm..
....kkrrk...nnd...
.....krk..........
'''
# flat on his back, crown to the left: from the brow up to the nose, the open mouth, the chin and down to his throat
UP = '''
.....k....oo.....
..k.kk...oooo....
...kkrwooooo.oo..
.kskkrroooookooo.
k.sskrwookkonnoo.
.kskkrrwoooooooo.
kskskkrroooooomm.
.kkskkwrkkonoomm.
ksskkkrrkoomnoom.
.kkkkkrwkmmnkmmd.
kk.kkkkrrkkkddd..
..kk.kkrr.k......
'''

# the knot is at the right of each
TAILS = dict(
    hang='''
...rr.
.rwrrr
rrrkdr
.d.rw.
...rr.
...d..
''',
    sway='''
...rr.
.rwrrr
wrrkdr
.dkrw.
..rr..
..d...
''',
    stream='''
......
rwrrrr
.drwrr
rrr.kd
.dr...
......
''',
    lift='''
rr....
.rwr..
..drrr
rwrrrr
.dd.kd
......
''',
    fall='''
..rwr
.rrrr
.rw.r
.r..d
.dr..
..r..
''',
)
