// the jungle pyramid on the last morning of the dry season: rust-red laterite and red brick,
// honey-buff sandstone, then bleached stone above the trees; one sun on the upper left, a storm
// coming from the right; shade teal, then slate, never purple or black
export const KOH_KER = {
  // each tile kit darkens toward its own material's shade, course by course
  ground: {
    sand: '#a86238',
    rock: '#2a4c58',
    grass: '#8a9448',
    // each the darkest tone of its own kit's stone, so deep courses darken without going grey
    kitShades: {
      earth: '#3c241c',
      laterite: '#7a3024',
      sandstone: '#5a4028',
      upper: '#5e5440',
      summit: '#574a38',
    },
  },
  // its own front layers stand before the fighters, so nothing more is laid there
  foreground: 'none',
  // what a raider knocks loose off a ledge or out of a cover: laterite, honey stone, leaf, straw
  debris: ['#a8482c', '#b88e56', '#5a7038', '#d8b860'],
  ambient: {
    shaft: '#f0e890',
    mote: '#fff6d0',
    bird: '#24382c',
    vulture: '#3a2a22',
    mist: '#e6e2a8',
    glints: ['#fff6d0', '#f8e8a0', '#dcd8c0'],
    leaves: ['#8a9448', '#d8b860', '#b89040', '#5a7038'],
    butterflies: ['#f0dc98', '#fff6d0', '#cf6a38'],
    shimmer: '#fff6d0',
    smoke: '#e8dcc0',
    // stone dust sifting off the torn tier, dark enough to show on the pale stone
    stoneDust: '#8a7a5c',
    // dust off the high terraces' torn edges
    edgeDust: '#d8d4c0',
    rain: '#c8dce6',
    lightning: '#f4f0dc',
    // a bolt's white core and its blue halo
    strike: ['#fff6d0', '#5c7890'],
    petals: ['#f4f0dc', '#dcd8c0'],
    windStreaks: ['#dcd8c0', '#8cb0c0'],
    // the fire baskets of the Red Gate: outer, middle and core of the flame, and its warm glow
    flame: ['#cf6a38', '#f0b060', '#fff6d0'],
    glow: '#a8482c',
  },
  // the moat's water seen between the causeway's piers: jade-teal, its top line and its glints
  pool: { body: '#4a8a78', line: '#dcd8c0', glint: '#fff6d0' },
  // the light laid on a zone's world: the cool shade of a hollow, a lamp's amber, daylight
  lights: {
    shade: '#2a4c58',
    deepShade: '#1c3440',
    amber: '#f0b060',
    cone: '#fff6d0',
    mote: '#fff6d0',
  },
  // each zone's grade (scenes' `grade` names these): a wash that cools as the storm comes, and the
  // sun's glow along the screen's left edge
  grade: {
    roadWash: '#e4f0c4',
    moatWash: '#fff4dc',
    tiersWash: '#fff0cc',
    stormWash: '#c8dce6',
    summitWash: '#b4ccd8',
    rainWash: '#88a8bc',
    greenGold: '#f0e890',
    whiteGold: '#fff0c0',
    paleGold: '#f8e8a0',
  },
  ride: {
    glow: '#8a7a48',
    core: '#9a8a50',
    ring: '#f8e8a0',
    mote: '#fff6d0',
    arrow: '#f8e8a0',
    arrowEdge: '#3a2a22',
    rope: '#5a3e2a',
    ropeEdge: '#3a2a22',
    shaft: '#14222c',
    dust: '#dcb878',
    wash: '#2a4c58',
  },
};
