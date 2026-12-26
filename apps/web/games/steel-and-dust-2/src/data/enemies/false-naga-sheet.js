// The False Naga stands in the pools behind the paving: the row of its feet is the top of its coil,
// which lies on the paving's top and on the water. Its sheet is as fine as the hero's (`density`), and it
// is cut into bands `bands` rows high (tools/sheet_bands.py), as its neck and its blades reach far from it
export const FALSE_NAGA_BOSS = {
  frameWidth: 560,
  frameHeight: 500,
  feetX: 360,
  feetY: 260,
  density: 1.5,
  bands: 20,
};

export const FALSE_NAGA_STRIPS =
  'idle 3, rise 6, bolts 5, bite 6/2, slap 5/4, rest 6, hurt 3, call 3, over 9, leap 10, end 8';

// lying dead (`end` from 4 on) it is drawn `raised` px higher, coil and all, for its jaw to lie on the
// paving
export const FALSE_NAGA_LIES = { strip: 'end', frames: [4, 5, 6, 7], raised: 5 };

// where the painted poses have what leaves or strikes, in screen pixels ahead of the middle of its coil
// and over the row it stands on
export const FALSE_NAGA_POINTS = {
  spits: { ahead: 40, up: 61 },
  bite: { ahead: 81, up: 36 },
  blades: { ahead: 65, up: 3 },
  headAtRest: { ahead: 43, up: 11 },
  vents: [
    { ahead: 12, up: 25 },
    { ahead: 12, up: 17 },
    { ahead: 12, up: 8 },
  ],
  // along the top of its neck as it rests, where the steam comes out over it
  steams: [
    { ahead: 4, up: 33 },
    { ahead: 14, up: 30 },
    { ahead: 25, up: 21 },
  ],
  headAtEnd: { ahead: 55, up: 10 },
  sheds: [
    { ahead: 32, up: 76 },
    { ahead: 8, up: 98 },
    { ahead: 1, up: 109 },
    { ahead: -38, up: 74 },
    { ahead: -36, up: 50 },
    { ahead: 23, up: 51 },
    { ahead: 8, up: 25 },
  ],
};
