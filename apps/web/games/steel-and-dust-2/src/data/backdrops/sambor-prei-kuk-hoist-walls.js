// what the two hoist rides pass on their walls (sambor-prei-kuk-rides.js): `from` is how far over
// the screen it leaves the piece's foot stands, `x` its left edge on the screen
const piece = (name, x, from, extra = {}) => ({ name: `dress/${name}`, x, from, ...extra });

// ledges with roots over their lips close to the hoist, passing quicker than its wall
const passing = (name, x, from) => piece(name, x, from, { parallax: 1.3, front: true });
const ledgeLeft = (from) => passing('ride-ledge-l', 0, from);
const ledgeRight = (from) => passing('ride-ledge-r', 326, from);

// the raiders' bamboo poles, each on a stone of its own and lashed to putlogs let into the wall
// (sp_ride_front.py)
const rail = (name, x, from) => ({ name, x, from });

const DOVE = ['dove-0', 'dove-2', 'dove-3', 'dove-4', 'dove-3'].map((frame) => `dress/${frame}`);

// a dove sat on a sill that goes up and away as the hoist comes level with it
const dove = (x, from) =>
  piece('dove-0', x, from, { frames: DOVE, period: 4, flies: { at: 110, dx: 0.7, dy: -0.5 } });

// up through the raiders' diggings to their gallery
export const LOW_SHAFT_PIECES = [
  rail('sp-hoist-rail-low', 98, 15),
  piece('dig-crack', 10, 90),
  ledgeLeft(40),
  ledgeRight(150),
];

// on up past the old temple's false door and its mended brick, all in the wall's own picture
// (sp_zone_terrace_shaft.py), to the light under the terrace
export const HIGH_SHAFT_PIECES = [
  dove(334, 470),
  // the raiders' landing out from the wall
  { name: 'decks/sp-boardwalk-112', x: 268, from: 380 },
  piece('rd-sacks', 286, 412),
  piece('torch-0', 352, 412, {
    frames: ['torch-0', 'torch-1', 'torch-2', 'torch-3'].map((frame) => `dress/${frame}`),
    period: 6,
  }),
  rail('sp-hoist-rail', 8, 51),
  rail('sp-hoist-rail', 346, 87),
  ledgeRight(600),
  ledgeLeft(250),
  ledgeRight(440),
];
