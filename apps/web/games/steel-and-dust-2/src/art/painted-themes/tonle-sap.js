// the old bank's sunlit slabs in the village's golden evening, the forest's grey ones in the mist, and the
// pale plates of the wreck under a storm
export const TONLE_SAP = {
  // the scenes' own front layers dress the boardwalk and the lake: forest ferns would float on the water
  foreground: 'none',
  ground: {
    sand: '#5a4a3e',
    rock: '#120f1c',
    // what the bank's deep earth darkens to, and the paler tone of its back walls
    kitShades: {
      tsBank: '#3a2417',
      tsBankBack: '#a88c60',
      tsForest: '#262a22',
      tsForestBack: '#6c7466',
      tsHull: '#0f1310',
      tsHullBack: '#5c665e',
      tsHullPool: '#171116',
      tsHullPoolBack: '#67625a',
    },
  },
  // what a raider knocks loose off a boat or the boardwalk: dark wet wood and a lamp-lit edge
  debris: ['#1a1418', '#3a2c26', '#6a523e', '#c88a4a'],
  // the first light under the storm's end
  grade: { firstLight: '#f4b478' },
  ambient: {
    // the low sun on the village's water, and the lanterns on the market's
    jadeGlints: ['#f4efc4', '#cfe0b4', '#9cc4a4'],
    coralGlints: ['#ffe0a8', '#f2a888', '#b87a78'],
    // the last light on the open lake, and the mist's on the forest's
    slateGlints: ['#f0c8a8', '#b4c4c8', '#8ca4ac'],
    reedGlints: ['#d4e8e0', '#a8c8c4', '#84aaa8'],
    // what light there is under the wreck's roof, and the storm's on the pool
    wreckGlints: ['#8fb4ac', '#5f8a86', '#466e6e'],
    poolGlints: ['#9cc0d8', '#6a8eae', '#4e7090'],
    firstLightGlints: ['#ffd9a0', '#e8a878', '#a88480'],
    trickle: ['#b4d4cc', '#4a6a68'],
    sparks: ['#fff0c0', '#ffae48', '#d8602a'],
    fireflies: ['#fff0a8', '#e0cc60'],
    smoke: '#68746a',
    forestMist: '#9cc0b8',
    rain: '#aac8eb',
  },
};
