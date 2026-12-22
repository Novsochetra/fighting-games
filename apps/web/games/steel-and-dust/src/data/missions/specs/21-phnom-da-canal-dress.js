import { gridOf } from './21-phnom-da-grid.js';

const { at } = gridOf(8);

const FAR_STAGE = at(68);
// a piece this far over the lake's bed lies on its water
const AFLOAT = 120;

// the levee's crest is an old brick dam: the fields' water runs out of its culvert, and a cart has
// left its wheel by the boundary post
const LEVEE = [
  [at(-18) + 2, 'rice-b'],
  [at(-15) + 2, 'canal-cart-wheel'],
  [at(-14) + 4, 'levee-culvert', -47],
  [at(-16) - 4, 'levee-roots-thin', -21],
  [at(-12) - 2, 'grass'],
  [at(-11) - 11, 'levee-roots', -35],
  [at(-11) + 9, 'rice-a'],
  [at(-8), 'drain', -36],
  [at(-7) - 4, 'rice-a'],
  [at(-7) + 14, 'roots-2', -21],
  [at(-5) + 6, 'krama-stump'],
  [at(-4) + 9, 'lotus-tall', -31],
  [at(-3) + 10, 'rice-b'],
  [at(-1) - 2, 'fish-trap'],
];

// a cormorant dries its wings on the head of the rope's post till somebody comes
const NEAR_STAGE = [
  [36, 'gong-swing'],
  [89, 'canal-drying', 58],
];

const FAR_LANDING = [
  [FAR_STAGE + 65, 'canal-cat'],
  [at(75) + 24, 'rice-b'],
  [at(75) + 52, 'canal-baskets'],
];

// the old water gate, passed close by just beyond the ferry's lane; the middle of its picture is 87 past
// its kerb's left end
const GATE = at(27);

// what still stands of the old jetty, and past the gate the last boards of the way it was part of, with
// the raiders' lamp over them: the middles of their pictures
const JETTY = 321;
const STUB = 710;
// a drowned tree whose trunk lies level over the water, a cormorant on its high branch
const SNAG = 887;

// tongues of the fields' mud go by on the middle water, under all that stands in it; the flood trails a V
// from each of the gate's feet
const IN_THE_LANE = [
  [360, 'canal-silt-run', AFLOAT],
  [872, 'canal-silt-run', AFLOAT],
  [JETTY, 'canal-jetty', AFLOAT],
  [STUB, 'canal-stub', AFLOAT],
  [GATE + 87, 'canal-gate', AFLOAT - 5],
  [GATE + 188, 'canal-fig', AFLOAT - 5],
  [GATE + 64, 'canal-gate-wash', AFLOAT - 1],
  [SNAG, 'canal-snag', AFLOAT],
  [SNAG + 42, 'canal-cormorant', AFLOAT + 78],
];

// against the pier's foot, further off than the ducks' lane, or they would sit on it
const WATER = [[at(34) + 5, 'canal-jar', AFLOAT + 4]];

export const CANAL_DRESS = [...LEVEE, ...NEAR_STAGE, ...IN_THE_LANE, ...WATER, ...FAR_LANDING];
