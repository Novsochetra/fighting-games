export const BOKOR = {
  ground: { sand: '#8a9a94', rock: '#1e3a40', grass: '#4a6a56', rim: '#d6e2de' },
  // its own front layers and fog already stand before the fighters
  foreground: 'none',
  debris: ['#6a7e7c', '#8a4a34', '#34464e', '#4a6a56'],
  ambient: {
    mist: '#dce6e4',
    mote: '#e8f0ee',
    bird: '#2a3440',
    bat: '#2e3238',
    rain: '#c8d8dc',
    lightning: '#e8f0f4',
    steam: '#e0e8e8',
    smoke: '#b8c4c4',
    glints: ['#f2f6f4', '#dbe5e6', '#b8c8cc'],
    shaft: '#d8ece8',
    leaves: ['#4a6a56', '#6a7a4a', '#8a4a34'],
    trickle: ['#c8dcdc', '#4a6a70'],
    // body, under the surface, surface line, glint
    cisternWater: ['#20373f', '#2f4c55', '#97a8a8', '#dbe5e6'],
    fireflies: ['#a8f0e8', '#d8fff8'],
    // bank, its lobes' shade, the warning lamp
    fogTide: ['#f2f6f4', '#dbe5e6', '#ffc860'],
    // core, glow, hot middle
    ghostLights: ['#8fd8d0', '#4aa6a8', '#e0fffa'],
    // straw, shade, brim edge
    hat: ['#c4a86a', '#8a6e3e', '#2a2a2e'],
    // flame, hot heart
    lamps: ['#ffc860', '#fff0c0'],
    liftDust: ['#a8b4b0', '#8a9a94', '#6a7e7c', '#e8c890'],
  },
  tints: { moonlit: '#9fb6cf' },
  grade: {
    silver: '#dce8e6',
    cloud: '#d0dcdc',
    rainWash: '#b8ccd4',
    cellarWash: '#9cb8b4',
    moonWash: '#94acc4',
    lampsOut: '#7890a8',
    silverRim: '#e4ecea',
    moonRim: '#c8d8e8',
  },
  lights: {
    cone: '#e0f0ec',
    dark: '#243c44',
    amber: '#ffc860',
    mote: '#f0f8f4',
  },
  ride: {
    glow: '#b08a4a',
    core: '#c09a58',
    ring: '#ffc860',
    mote: '#f0f8f4',
    arrow: '#ffc860',
    arrowEdge: '#1e3a40',
    rope: '#3a4a50',
    ropeEdge: '#1a262c',
    shaft: '#1e2a30',
    dust: '#a8b4b0',
    wash: '#243c44',
    crack: '#1a262c',
  },
};
