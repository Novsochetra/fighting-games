"""The Thorn Bearer's head, drawn by hand: a quilted hood with a checked krama tied round it at the brow, and the krama's
knot and ends at his nape. The hood is as big in every one of them, however his head is thrown, and never of his face's
colours, or he looks bald: dark cloth, a seam from the crown to behind the ear and a dark edge round the face."""
KEY = dict(
    k='line', t='tan', s='tan_shade', l='skin_light', o='skin', n='brown', w='cream', c='cream_shade',
    b='breech', g='breech_light', r='red', d='red_shade',
)

# in profile, the krama down from his brow to his nape, a hard brow under it, chin at the last row
AHEAD = '''
.....sssns....
...stttsnsss..
..stttsnsssss.
.sttssnssrwrrw
.sssnrrwrwrrwr
rwrrwrwrrkkkkk
drrwrnssskokko
sssssnsssklwko
sssssnssskllll
nsssssnsskolloo
.nssssnnskolkk.
..nnssssnkkooo.
....nnnsssnnn..
......nnnn.....
'''
# his teeth set for the shove
SET = '''
.....sssns....
...stttsnsss..
..stttsnsssss.
.sttssnssrwrrw
.sssnrrwrwrrwr
rwrrwrwrrkkkkk
drrwrnssskokko
sssssnsssklwko
sssssnssskllll
nsssssnsskolloo
.nssssnnskowwk.
..nnssssnkkokk.
....nnnsssnnn..
......nnnn.....
'''
# teeth bared and a glare over them: the shove itself
BARED = '''
.....sssns.....
...stttsnsss...
..stttsnsssss..
.sttssnssrwrrw.
.sssnrrwrwrrwr.
rwrrwrwrrkkkooo
drrwrnssskokkko
sssssnsssklwkoo
sssssnsssklllloo
nsssssnsskonlloo
.nssssnnskkkkkk.
..nnssssnkwwwwk.
....nnnsskkookk.
......nnnnkooo..
'''
# teeth set, eyes shut: a blow, or the ground at his back
CLENCHED = '''
.....sssns....
...stttsnsss..
..stttsnsssss.
.sttssnssrwrrw
.sssnrrwrwrrwr
rwrrwrwrrkkkkn
drrwrnssskkkoo
sssssnsssklkkk
sssssnssskllll
nsssssnsskolloo
.nssssnnskowwk.
..nnssssnkkokk.
....nnnsssnnn..
......nnnn.....
'''
# the krama's knot and its two ends at his nape: hanging, blown out behind him, and thrown up
TAILS = dict(
    rest='''
..rr
.rwr
.drd
.rr.
.wrr
rrdr
rd.d
.d..
''',
    out='''
..rr
.rwr
rrdd
wrrr
rrdr
d..d
''',
    up='''
.rr.
rwrr
.drr
rrrd
wr..
d...
''',
)
