// the hill in the flood, at the height of the monsoon: a grey afternoon over drowned rice fields, a
// storm out of the left, a cave lit by candles, and gold under the cloud on the summit. The flood is
// one colour from end to end, opaque silty ochre with pale pewter lights, never blue
export const PHNOM_DA = {
  ground: {
    sand: '#8a7650',
    rock: '#3a3a34',
    grass: '#7a8a4a',
    rim: '#e6e0c4',
    // each the darkest tone of its own kit, so deep ground darkens without going grey or blue
    kitShades: {
      pdFields: '#241e1a',
      pdSluice: '#201a1a',
      pdVillage: '#221e20',
      pdCut: '#2a1010',
      pdCave: '#201b1d',
      pdCaveRock: '#201b1d',
      pdTerrace: '#281616',
      pdCourt: '#28151a',
      // the back walls a fight is seen against, paler and flatter than the ground in front
      pdFieldsBack: '#7c8478',
      pdSluiceBack: '#6c706a',
      pdVillageBack: '#66707a',
      pdCutBack: '#8c5648',
      pdCaveBack: '#74747e',
      pdCaveRockBack: '#74747e',
      pdTerraceBack: '#9a7468',
      pdCourtBack: '#9a7868',
    },
  },
  // its own front layers stand before the fighters
  foreground: 'none',
  debris: ['#a8482c', '#8a7650', '#5e7040', '#d8b860'],
  ambient: {
    rain: '#cdd8d4',
    mist: '#cfd6cc',
    trickle: ['#dfe4d8', '#7a6a48'],
    glints: ['#f4f0dc', '#dcdccc', '#c4bea0'],
    // deep, under the surface, surface line, glint
    cisternWater: ['#4a3e24', '#6a5830', '#c4bea0', '#f0ead0'],
    seaGlow: '#dcdccc',
    lightning: '#e6ecec',
    strike: ['#f4f4ec', '#9aaab0'],
    steam: '#dce0d4',
    smoke: '#8c8c84',
    shaft: '#fbe6ac',
    mote: '#fff2cc',
    bird: '#33383a',
    bat: '#26221f',
    leaves: ['#8a9448', '#c8b05a', '#5e7040', '#b88a44'],
    // frangipani: cream petals, yellow hearts
    petals: ['#fdf6e0', '#f6e0a0', '#f0c860'],
    butterflies: ['#f4e6a8', '#fdf6e0', '#e09a40'],
    // straw, shade, brim edge
    hat: ['#cdb06c', '#8f7440', '#2c2a26'],
    // flame, hot heart
    lamps: ['#ffb858', '#fff0c4'],
    flame: ['#d8602c', '#ffa844', '#fff2bc'],
    glow: '#c8702c',
    embers: ['#ffe08a', '#ff9a3e', '#c8501c'],
    sparks: ['#fff2b8', '#ffc058', '#e07030'],
    liftDust: ['#b89a74', '#8a7650', '#a8482c', '#e0c89a'],
  },
  // what is thrown up out of a pool is as brown as it
  siltPools: true,
  pool: { body: '#7c6636', line: '#c0c0b0', glint: '#e6e4d4' },
  tints: { pewter: '#c0ccc4', rain: '#a8bcc0', cave: '#a89a84', gold: '#ffdc98' },
  // each zone's wash, and the light along the screen's left edge
  grade: {
    pewter: '#dce4dc',
    slate: '#b8ccd0',
    storm: '#a4b8c0',
    umber: '#c8b494',
    silver: '#e8ece0',
    gold: '#ffe8b8',
    pewterRim: '#f2ead0',
    paleGold: '#f8e0a0',
    goldRim: '#ffd070',
  },
  lights: {
    cone: '#e4ecdc',
    dark: '#26282a',
    shade: '#3a4444',
    amber: '#ffb858',
    gold: '#ffd884',
    mote: '#fff2cc',
  },
  ride: {
    glow: '#b07a3c',
    core: '#c8924c',
    ring: '#ffb858',
    mote: '#fff2cc',
    arrow: '#ffb858',
    arrowEdge: '#2c2420',
    rope: '#6a5436',
    ropeEdge: '#2c2420',
    shaft: '#241e1a',
    crack: '#241e1a',
    dust: '#c8a47c',
    wash: '#2e2a26',
  },
};
