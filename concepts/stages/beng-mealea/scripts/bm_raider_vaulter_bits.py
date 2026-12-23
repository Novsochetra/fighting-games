"""What else of the Pole Vaulter is drawn by hand: the hem of his vest, his open hands and his bare feet."""

# the back of his vest under the coil, which flaps a beat after his steps
HEMS = dict(
    low='''
...u
..uu
..uu
.uub
.ubb
..b.
''',
    level='''
...u
.uuu
uuub
uubb
.bb.
''',
    high='''
u..u
uuuu
uuub
.ubb
''',
)

# his breeches from under the belt to the hip, as a blow bends him over them: two tones and the belt's line
WAIST = '''
aaaaaaaaaaaaaa
kkkkkkkkkkkkkk
cccccccccaaaaa
ccccccccccaaaa
ccccccccccaaaa
ccccccccccaa
'''

# his far forearm with its bound wrist, down to a hand that has the pole higher than the near one
FOREARM = '''
moo...
mooww.
dmowwv
.dmvwv
..dvv.
'''

# a hand with nothing in it, its fingers up, and ahead
OPEN = dict(
    up='''
.o.o.
oo.oo
.oooo
.ooo.
''',
    ahead='''
..oo.
.oo..
ooooo
ooo..
.ooo.
''',
)

# a bare foot flat on the floor, its toes to the right
SOLE = '''
.ooo.....
.oooo....
ooooooo..
mmmmmmmmm
'''

# the far one on its heel, for a step: its sole one straight edge up to the toes, in his shade
TOES_UP = '''
mdddm....mm
mddddmmmmdd
mdddddddddd
mddddddd...
.ddd.......
'''
