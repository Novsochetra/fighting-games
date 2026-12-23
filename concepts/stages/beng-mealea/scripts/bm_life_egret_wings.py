"""The egret in the air, letter by letter, as in bm_life_egret_rows.py. Every wing has its flight feathers
standing out along its hind edge, a row of light and a row of shade."""

# the same legs drawn out behind her in flight
TRAILING = '''
    .....LLL
    lllllll.
    .lll....
'''
FLIGHT = '''
    ..................DDD.....
    .....CDDDDDDDDD..DDeDyyyyY
    ....BDDDDDDDDDDDBDDBYYY...
    .....BBDDDDDDDDBDDDB......
    .......ABBBBDDDBBDB.......
    ..........AABBBBBB........
'''
# the near wing of each beat, from its tip to its root at the shoulder
RAISED = '''
    .CD........
    CDDD.......
    ACDDD......
    BACDDD.....
    .ABCDDD....
    .BAACDDD...
    ..ABACDDD..
    ..BAABCDDD.
    ...ABACCDDD
    ....AABCDDD
    .....AABCDD
    ......aABCD
    .......aABC
'''
SPREAD = '''
    CDDD...........
    ACDDDDD........
    .BABCDDDDD.....
    ..ABABCCDDDDD..
    ....ABABCCDDDDD
    ......aABABCDDD
    .........aaABCD
'''
LEVEL = '''
    CDDDDDDD.......
    ABABCCDDDDDDD..
    ..AABABABCCDDDD
    ......aaABABCDD
'''
LOWERED = '''
    DDDDDD...
    CDDDDDD..
    .BCDDDDD.
    .ABCDDDD.
    ..ABCCDDD
    ..aABCDDD
    ...ABCCDD
    ...aABCDD
    ....ABBCD
    .....aABC
    ......AAB
'''
DEEP = '''
    CDDDDD.....
    BCDDDDD....
    .ABCDDDDD..
    ..AABCCDDD.
    ....aABCCDD
    ......aABBC
    ........aAA
'''
# folded at the wrist on its way up: the arm rises from the shoulder, the hand still trails
RECOVERED = '''
    ........CDDD.....
    .....CDDDDDDD....
    ..CDDDCDDDDDDD...
    CDBABACCBCDDDDD..
    ABAAa...aABCDDD..
    .A........aBCDDD.
    ...........ABCDD.
    ...........aABCDD
    ............aABCD
    .............aABC
'''
