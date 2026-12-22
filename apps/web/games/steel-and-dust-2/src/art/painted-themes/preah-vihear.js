// the mountain temple from the cliff's foot to its edge, late in the day: dry ochre earth and
// slate-shadowed sandstone under an amber, then orange, then red sun on the right; `rock` is the
// shade a tile body's deep courses lean to
export const PREAH_VIHEAR = {
  ground: { sand: '#b58450', rock: '#1c2333', grass: '#e8c060' },
  // its own front layers stand before the fighters, so nothing more is laid there
  foreground: 'none',
  // what a raider knocks loose off a ledge: sandstone, laterite, slate and straw
  debris: ['#b58450', '#8a3e2c', '#3d4e6e', '#e8c060'],
  ambient: {
    shaft: '#ffd070',
    mote: '#ffe6a8',
    bird: '#2a2a30',
    vulture: '#3a2a22',
    mist: '#f0c890',
    leaves: ['#b0622e', '#e8c060', '#7a7434', '#f4e0a0'],
    butterflies: ['#ffd070', '#f4e0a0', '#f2843c'],
    // white frangipani petals and pale grass seed on the wind, and the wind's own streaks
    petals: ['#fff4e0', '#f4e8d0', '#f0dca8'],
    windStreaks: ['#fff0d0', '#f0c890'],
    smoke: '#d8c0a0',
    // the gust's dust wall (shadow, body, lit top), its streaks (head, tail) and the leaves it throws
    windCurl: ['#8a6a4a', '#b58450', '#d9a45e', '#fff0d0', '#f0c890', '#b0622e'],
  },
  // each zone's grade over the world and the fighters: a wash that warms as the sun sinks, and the
  // sun's own light coming in from the right edge (scenes' `grade` names these)
  grade: {
    stairsWash: '#ffd9a8',
    causewayWash: '#ffc890',
    edgeWash: '#ffa878',
    amber: '#f4b860',
    orange: '#f2a03c',
    deepOrange: '#f2843c',
    redOrange: '#e8562a',
    // the Cliff Edge once the Kite Lord turns: the light goes to blood
    bloodWash: '#ff7a5a',
    crimson: '#d8322a',
  },
  // the lift's column of light is a dim gold, so added over the basket it stays under a quarter of
  // the light's strength and the basket keeps its own colours; the ring and arrow catch the eye
  ride: {
    glow: '#997d43',
    core: '#a0844a',
    ring: '#ffd070',
    mote: '#ffe6a8',
    arrow: '#ffd070',
    arrowEdge: '#3a2a22',
    rope: '#5a3a26',
    ropeEdge: '#3a2a22',
    shaft: '#1c2333',
    dust: '#d9a45e',
    wash: '#2a3550',
  },
};
