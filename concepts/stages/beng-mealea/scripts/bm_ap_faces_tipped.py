"""Her face as she drifts, tipped forward, drawn by hand on the painter's: with her eyes shut, and turned
seven eighths of the way to profile. Read as the maps of bm_ap_faces."""
CLOSED = [
    (201, 48, ['.bccccccccbcc', 'cbddddddddbcc', 'ccdddddddddcc', '0cdddddddddcc', '.00cddddddc00', '..b00000000bc', '...cbcbcbcc..']),
    (217, 49, ['ecccbc', 'ecdddc', 'e0cddc', '.c0000', '.acbcb']),
]
TIGHT = [
    (201, 45, ['....000000beee', '...cccb00000be', '..ccdddccb000b', '..cdddddddccba', '.cccbbbbbcccab', '.bcccccccccbce', '.00ccccccccaac',
               '..b000000000bc', '..cbbbbbbbbcad', '...cccccccccde']),
    (215, 45, ['eeeeeccc', 'eeeee000', 'beeb000c', 'aec0bccc', 'becbcddc', 'eeebbbbc', 'eeabccb0', 'eea0000.', 'eebbbbcc']),
]
# as the painter turned her in ap-faces.png: her near eye close to the bridge of her nose, a sliver of the
# far one past it, the tip of her nose on the line of her cheek, and below it lips and chin each a step out
SEVEN_EIGHTHS = [
    (212, 33, [
        '..........12210_', '..........01220_', '220caffdc001220_', '204caffec001210_', '20cdafffc001110_',
        '0cebafffdc01110_', 'bceaffffdc01110_', 'ceebffffdc0010__', 'eeafffffdc0010__', 'eabeffffdc0010__',
        'aaeeffeedc0010__',
    ]),
    (197, 44, [
        '2221012110aceeebeeefeedcc000___', '22201111100000001eeeedcc000____', '222001003bbbb00001eee10000_____',
        '2220001ccccccccc11eeecbb00_____', '22200acccccaaaaabcceebca00_____', '2230cdaacaacdddeabcecbc00______',
        '2330ceb3000000003ccecb0000_____', '231aceecc0e10001bceeca000______', '230aceeeede12421cceecb1c0______',
        '230ceeeeeeeccccceeeedbcc0______', '230ceeeeffeeeeeeeeeeeecb0______', '_30ceeeffffeeeeeeeeeeedb0______',
        '_10ceeeffffeeeeeeeeeeeec0______', '_0aceefffffeeeeeeeeeeeedc0_____', '_0bdeefffffeeeeeeeeeeeedc0_____',
        '__0cdeeffffeeeeeeeeeeedcb0_____', '__0cdeeefffeeeeeeeea3cb0_______', '__0cddeeeeeeeeeeeeec3c0________',
        '__0ccddeeeeeeeeeeeedcc0________', '__00cdddeeeeeeeeeddccc0________', '___0ccdddeeeeeecba33aab0_______',
        '____0ccddddeeeeecbbbab0________', '_____0ccdddddeeeedcca0_________', '______0ccdddddeeeeedcc0________',
        '_______0ccddddeeeeddcb0________', '________0ccddddeeedcc0_________', '_________00cddddddcc0__________',
        '___________00ccccc00___________', '_____________00000_____________',
    ]),
]
TIPPED = {'calm': [], 'closed': CLOSED, 'tight': TIGHT}
# turned, her eye lies two pixels nearer her nose, and the sliver of the far one is shut as well
FAR_SHUT = [(218, 49, ['cc0', 'dc0', '000', 'bcc'])]
TURNED = {'calm': [], 'closed': [(CLOSED[0][0] + 2, *CLOSED[0][1:]), *FAR_SHUT]}
