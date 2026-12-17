// cream sandstone and red laterite in the late afternoon under the silk-cotton trees: honey-gold
// light from the upper left, slate in the shade, the stage's own glow amber
export const TA_PROHM = {
  // a warm rim of the low sun along the tiled tops
  ground: {
    sand: '#c8b48a',
    rock: '#3a485c',
    grass: '#7d8c3e',
    rim: '#ffd890',
    // each kit's deep courses darken toward its own stone's shade, not the road's slate
    kitShades: { laterite: '#2e1e24', gallery: '#1c2832', roof: '#2c2a2c', court: '#1e2c30' },
  },
  // its own front layers stand before the fighters, so nothing more is laid there
  foreground: 'none',
  // what a raider knocks loose off a ledge: sandstone, laterite and leaves
  debris: ['#cbb98a', '#9a4e32', '#6e7a5a', '#7d8c3e'],
  ambient: {
    shaft: '#ffe2a0',
    mote: '#fff3c4',
    leaves: ['#9aa23c', '#c9a13a', '#7d8c3e'],
    mist: '#d8dcc0',
    bird: '#3a3a30',
    butterflies: ['#ffd27a', '#f4efe0', '#c9a13a'],
    fireflies: ['#ffe08a', '#ffb347'],
    bat: '#2a2f3a',
    trickle: ['#c8d8d8', '#5a6a70'],
    // silk-cotton fluff drifting down in the Great Tree's court
    fluff: ['#f4efe0', '#e8e0c8'],
  },
  // the light laid on a zone's world: daylight through the holes, the pale glow of the arch, the
  // dark of under the ground and the amber of the lift
  lights: {
    cone: '#ffe2a0',
    arch: '#fff3c4',
    dark: '#3a485c',
    amber: '#ffb347',
    mote: '#fff3c4',
  },
  ride: {
    glow: '#ffb347',
    core: '#ffd27a',
    ring: '#ffd27a',
    mote: '#fff3c4',
    arrow: '#ffd27a',
    dust: '#cbb98a',
    wash: '#3a485c',
    crack: '#2a3442',
  },
};
