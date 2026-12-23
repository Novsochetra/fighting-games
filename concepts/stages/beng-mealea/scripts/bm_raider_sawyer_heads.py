"""What the Sawyer wears above the shoulders, drawn by hand: his head, the ends of the krama tied round
it, the krama round his neck and the straw hat on his back."""
KEY = dict(
    k='line', s='breech_light', r='red', w='white', d='skin_shade', m='skin_mid', o='skin', n='skin_dark',
    l='light', b='hide', h='hide_shade', t='straw',
)

# in profile, a heavy jaw, chin at the last row; his hair ends at the ear and his neck is in the shade of it
AHEAD = '''
....ksskk...
..ksskskskk.
..krwrrwrrw.
.krrrwrrwrr.
.krwrrwrrwrk
.ksskkkddddk
..kkokokkkk.
..kmnooowko.
..nddooooooo
..nddoooood.
...ndmoomkk.
...ndmooooo.
....ddmmooo.
'''
# teeth set against a blow
CLENCHED = '''
....ksskk...
..ksskskskk.
..krwrrwrrw.
.krrrwrrwrr.
.krwrrwrrwrk
.ksskkkdkkkk
..kkokookko.
..kmnokkkko.
..nddooooooo
..nddooooooo
...ndmomwwk.
...ndmookko.
....ddmmooo.
'''
# thrown back by a blow, his face to the sky
BACK = '''
...kskrrwo....
.ksskkrwrroo..
.sskkrrwdooooo
ksskkwrrdokkoo
sskkrrwkdooook
kskkrwrkmoookk
.kkrrrkomoowwn
..krwkkknooomo
...kk..nddmoo.
.........ddm..
'''

# flat on his back, crown to the left: from the brow up to the nose, the open mouth, the chin and down to his throat
UP = '''
..........oo.....
.........looo....
....rrwooooo.oo..
..skrwrddooonooo.
.sskrrwokkoonoooo
ksskkrrwooooooooo
.kskkwrrdoooooomm
kskkkrwrkkonooomm
kkkkkrrwkoomnoomd
.kkkkkrrkmmdkmmd.
.kkkkkwrrkkkddd..
...kkkkrrkk......
'''

# the knot is at the right of each
TAILS = dict(
    rest='''
.rr.
rwrr
.drr
rr..
''',
    up='''
rr..
.rwr
..rr
.dr.
''',
    down='''
....
.rrr
rwrd
rd..
''',
)

# the krama round his neck, its ends blown back or swung ahead of him
SCARVES = dict(
    ahead='''
.rrwr.....
rrwrrwrrw.
.dwrrwrrwr
...drrwrrw
.....drrrd
.......dd.
''',
    back='''
.rrwr.....
rrwrrwrrw.
.dwrrwrrwr
.rrdrrwrrd
rwr..ddrd.
.d........
''',
)
# hung on his back by its string, seen from its edge: the brim from his neck down past the shoulder, and the crown
# out behind it with its red band
HAT = '''
.............tt
...........tllt
..........tlltb
.....tt..tlltbh
...tlllr.tlltbh
..tlllrrtlltbhh
.tllltrrtlltbh.
.tllltrrtlltbh.
tlllttrtlltbhh.
tllltrrtlltbh..
tllttrtlltbhh..
.tttrrtlltbh...
..bbbtlltbhh...
.....tlltbh....
....tlltbh.....
....tlltb......
....tttb.......
.....bb........
'''
# a bare fist round a stick, knuckles up
FIST = '''
.ooo.
loooom
onomom
ommmm
'''
