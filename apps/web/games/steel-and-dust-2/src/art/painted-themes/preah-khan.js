// Preah Khan of Kampong Svay at the end of the dry season, from a white-gold afternoon to a copper dust
// storm: rust-red laterite, grey-buff sandstone, straw and ochre dust under a sun on the right, every
// shade a dusty teal. No pink, no purple, no emerald, nothing black
export const PREAH_KHAN = {
  ground: {
    sand: '#c49a62',
    rock: '#2b3a3c',
    grass: '#c9a24e',
    rim: '#ffe2a4',
    // a kit's shade, and the paler tone its back walls are laid in
    kitShades: {
      pkRoad: '#26343c',
      pkRoadBack: '#5f5348',
      pkBed: '#4a4f4a',
      pkBedBack: '#e4c698',
      pkWall: '#283a40',
      pkWallBack: '#6a5244',
      pkGallery: '#2a3f40',
      pkGalleryBack: '#5d6658',
      pkCourt: '#38403c',
      pkCourtBack: '#77604a',
    },
  },
  // its own front layers stand before the fighters, so nothing more is laid there
  foreground: 'none',
  // what a raider knocks loose: laterite, sandstone and their shade, or it would lie on the floors like confetti
  debris: ['#a8583a', '#b98a5a', '#6a4632', '#8a6448'],
  ambient: {
    shaft: '#ffe2a4',
    mote: '#fff0c8',
    // gold dust in a beam that falls into a hall: in its middle, and near its sides
    beamMote: ['#ffe2a4', '#d8a860'],
    smoke: '#8c7a66',
    // the storm's wisps, copper: their middle and their ends
    stormStreaks: ['#efbd80', '#cd935c'],
    sandDrift: ['#f0d09a', '#d8a868', '#c08a50'],
    // out of the joints of the galleries' low roofs, in the tones of their stones
    roofGrit: ['#936a47', '#72523a'],
    // a drop off their arches with the evening in it, and where it strikes
    hallDrips: ['#d8a066', '#8a5a34'],
    // the storm front: its body, its billows' shade, the lamp or the eyes in it
    fogTide: ['#da9f5e', '#94582a', '#ffcf6a'],
    bird: '#3a3c3c',
    bat: '#24150f',
    vulture: '#4a4038',
    hat: ['#d0b070', '#94703e', '#3a302a'],
    leaves: ['#b0622e', '#d8a848', '#8a7a3c', '#c98a4a'],
    // teak and flame-tree leaves on the road
    redLeaves: ['#8f4c2a', '#b0692f', '#bd8c42'],
    glints: ['#fff6dc', '#ffdc98', '#d8a860'],
    // a drop's ring on the galleries' pool: no lighter than what the evening paints on it
    poolRings: ['#8a5a34', '#be8f59'],
    trickle: ['#bcd0c4', '#4a6a6a'],
    glow: '#ff9c3c',
    embers: ['#ffe08a', '#ff8a34', '#c4481e'],
  },
  // the lily moat, and the baray's last pool
  pool: {
    ...{ body: '#2c4a4c', line: '#d8a868', glint: '#ffe4b0' },
    strokes: ['#a8865a', '#5c7a68', '#3f6460', '#31545a', '#233f44'],
    // its tones from its edge to the viewer, the most and the least light on what laps at the stone, and how many rows of
    // that are wet at the least
    fade: ['#2c4a4c', '#2c4a4c', '#2c4a4c', '#2c4a4c'],
    ...{ lap: ['#d8a868', '#a8865a'], wet: 2 },
  },
  // a zone's own water, by the name its scene gives (`pool`), and what stirs it shows (`wade`): in the galleries old and
  // brown under the last of the evening
  pools: {
    hall: {
      ...{ body: '#2e1d16', line: '#8a5a34', glint: '#ffbf2e' },
      strokes: ['#8a5a34', '#6b3f26', '#553020', '#452a1d', '#3a241b'],
      fade: ['#422c24', '#3a2620', '#35221c', '#31201a'],
      ...{ lap: ['#6b3f26', '#553020'], wet: 0 },
      wade: {
        ...{ foam: '#f0d3a0', pale: '#be8f59', ring: '#8a5a34' },
        // no lighter than the split's own light on it: only a drop here and there is
        ...{ crest: '#be8f59', cup: '#8a5a34' },
        ...{ likeness: '#20140f', gold: '#e9a951' },
      },
    },
    // cool and dark as the evening is over, with the last copper on it
    moat: {
      ...{ body: '#2b312e', line: '#9b653d', glint: '#e0a25a' },
      strokes: ['#9b653d', '#6b4c36', '#4a4338', '#3a403a', '#2a302e'],
      // the tones of the painted lake beside it, or the two waters meet in an upright line where the quay ends
      fade: ['#313833', '#2f3631', '#2e3430', '#2d332f'],
      ...{ lap: ['#6b4c36', '#4a4338'], wet: 0 },
      wade: {
        ...{ foam: '#e0b684', pale: '#a4714a', ring: '#6b4c36' },
        ...{ crest: '#a4714a', cup: '#6b4c36' },
        ...{ likeness: '#1f2422', gold: '#e2a45c' },
      },
    },
  },
  // each zone's wash (`multiply`) and the sun's own light at the right edge (`sun`), as the sun sinks
  grade: {
    barayWash: '#ffe0ac',
    baraySun: '#ffc868',
    // both ends of the court gone, the sun a dull coin
    stormDeep: '#d89458',
    dullCoin: '#d8662c',
    // the wind let go
    clearWash: '#ffe2b8',
  },
  // a road without this group shows no glow of its lamps (drawZoneLights); these are pictures and need no colour of it
  lights: {},
  // the fall through the gate's roof: dust and gold
  ride: {
    glow: '#b08244',
    core: '#c8964e',
    ring: '#ffbe5c',
    mote: '#fff0c8',
    arrow: '#ffd070',
    arrowEdge: '#3a302a',
    rope: '#8a6237',
    ropeEdge: '#4a3624',
    shaft: '#2b3a3c',
    dust: '#dcb67c',
    dustShade: '#a87c4c',
    // the sand that goes up past him, in the browns of the wall
    grain: '#a8784e',
    grainShade: '#76502f',
    wash: '#2c4a4e',
    // under a block that hangs or has come down: these stones have no blue in their shade
    blockShade: '#1e120e',
    crack: '#3a302a',
  },
};
