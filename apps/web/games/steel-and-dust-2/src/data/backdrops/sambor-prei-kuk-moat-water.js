// the water's top in front of the waders, a few rows over their feet; the pictures start three rows
// over it, where the stone that stands in it is wet
const SURFACE = 193;
const WET_FROM = SURFACE - 3;
// where the waders' feet are, and where they ring the water
const FEET = 200;

const laid = (sprite, [from, to], place) => ({
  ...{ kind: 'seaStrip', plane: 'front', color: 'mote', sprite, from, to, drift: 0 },
  ...place,
});

// each stretch of shallows has its own picture, laid still at the world's pace so the arches and the
// culvert's lamp are given back under themselves; loose ripples drift over it
const still = (sprite, span) => laid(sprite, span, { surface: WET_FROM, alpha: 0.8 });

const drifting = (span, drift) =>
  laid('mo-wade-ripple', span, { surface: SURFACE, drift, alpha: 0.7 });

// the pool's own line is ruled straight across, six rows down these pictures: the same water laid
// whole over it
const mend = (sprite, span) => laid(`${sprite}-mend`, span, { surface: WET_FROM + 6 });

// whole over the shell's two shores, so their sills stand in the water and not on it
const SHORE_FEET = [
  ['mo-shore-foot-a', 635],
  ['mo-shore-foot-b', 676],
].map(([sprite, left]) => laid(sprite, [left, left + 52], { surface: WET_FROM }));

// only its rings and its one slow glint show: the rest is the painted water's own colour
const rings = ([from, to]) => ({
  ...{ kind: 'waterStrip', plane: 'front', color: 'wadeWater', from, to },
  ...{ surface: FEET, depth: 2 },
});

const SPANS = [
  ['mo-wade-moat', [130, 770]],
  ['mo-wade-marsh', [1010, 1092]],
];

// the tower shell in the water: upright until it is felled, then all along the bridge it makes
const SHELL_GIVEN_BACK = [
  {
    ...laid('mo-shell-shade', [602, 718], { surface: WET_FROM, alpha: 0.72 }),
    topple: { look: 'shell', down: false },
  },
  { ...still('mo-shell-stands', [572, 646]), topple: { look: 'shell', down: false } },
  { ...still('mo-shell-lies', [604, 776]), topple: { look: 'shell', down: true } },
];

// where no deck or stump stands over the water, so nobody up there rings it
const OPEN_WATER = [
  [300, 332],
  [396, 428],
  [636, 764],
  [1036, 1068],
];

// the rocks each stretch runs in behind, by the left edge and the width of their picture
const BANKS = [
  ['mo-bank-landing', 124, 51],
  ['mo-bank-court', 734, 49],
  ['mo-bank-marsh-a', 1004, 28],
  ['mo-bank-marsh-b', 1064, 36],
];

export const MOAT_WADE = [
  // whoever is under the causeway's deck is in its shade
  laid('mo-deck-shade', [140, 300], { surface: 150, alpha: 0.24 }),
  ...SPANS.map(([sprite, span]) => still(sprite, span)),
  ...SPANS.map(([sprite, span]) => mend(sprite, span)),
  { ...still('mo-wade-deep', [596, 644]), alpha: 1 },
  ...SHORE_FEET,
  ...SHELL_GIVEN_BACK,
  ...SPANS.map(([, span], i) => drifting(span, i % 2 ? 0.12 : -0.1)),
  ...OPEN_WATER.map(rings),
  ...BANKS.map(([sprite, left, width]) =>
    laid(sprite, [left, left + width], { surface: SURFACE - 7, alpha: 1 }),
  ),
];
