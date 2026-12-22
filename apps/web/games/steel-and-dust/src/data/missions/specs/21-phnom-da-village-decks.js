import { gridOf } from './21-phnom-da-grid.js';

const { at } = gridOf(12);

const THICK = 16;
const STRUT = 15;

// every floor of the village is a deck on posts, [first block, last, underside]: the ground is drawn
// a block deep, and the columns left whole between two of these are its posts
const BAYS = [
  [3, 7, 16],
  [8, 11, 48],
  [12, 16, 48],
  [17, 19, 48],
  [23, 25, 32],
  [26, 29, 32],
  [30, 33, 32],
  [34, 38, 48],
  [39, 41, 16],
  [45, 47, 16],
  [48, 52, 48],
  [53, 55, 48],
  [57, 59, 64],
  [60, 62, 64],
  [65, 67, 16],
  [68, 70, 16],
  [71, 72, 32],
];

// where a picture of its own stands in for the kit's pile: the piles of the landing's low deck, the forked
// trunk under the short deck, the headman's stair, none of whose ground is drawn
const OPEN = [
  [0, 3, 16],
  [47, 48, 32],
  [63, 64, 64],
  [64, 65, 48],
];

export const VILLAGE_DECKS = [...BAYS, ...OPEN].map(([from, to, under]) => [
  at(from),
  at(to),
  under,
]);

// a knee brace from each post up to the deck it carries, where there is height for one; the last
// deck before a gap stands out over the water with none on that side, the bridge head's short one
// lies on its trunk
const OPEN_ENDS = [19, 23, 71];
const isOpenEnd = (block) => OPEN_ENDS.includes(block);

const STRUTS = BAYS.filter(([, , under]) => under >= 32).flatMap(([from, to]) => [
  ...(isOpenEnd(from) ? [] : [[at(from), 'strut-l', -THICK - STRUT]]),
  ...(isOpenEnd(to) ? [] : [[at(to) - STRUT, 'strut-r', -THICK - STRUT]]),
]);

// the pictures of the posts end this far under the road's 0, where the flood hides them
const POST_FOOT = 24;

// what each post is over the kit's own sawn pair, [block, picture, its deck's rise]: the shade under
// the boards and the weed at the water line, and every third one a trunk or a bundle of bamboo
const POSTS = [
  [7, 'step-block', 48],
  [11, 'post-64', 64],
  [16, 'trunk-64-a', 64],
  [25, 'post-48', 48],
  [29, 'bundle-48', 48],
  [33, 'post-56', 56],
  [38, 'post-64', 64],
  [41, 'post-32', 32],
  [52, 'trunk-64-b', 64],
  [55, 'post-64', 64],
  [56, 'post-weed-a', 80],
  [59, 'bundle-80', 80],
  [62, 'post-80', 80],
  [67, 'post-weed-b', 32],
  [72, 'post-48', 48],
];

// the ways up and down that are wider than their block: [column, picture, the rise it stands on]
const STEPS = [
  [at(47) - 5, 'step-fork', 32],
  [at(63) - 2, 'stair-48', 80],
  [at(70) - 5, 'step-stump', 32],
];

// what binds each pair of piles, no two alike on a screen: [block, picture, rows under the walk line
// to its foot]
const TIES = [
  [11, 'tie-hoop', 29],
  [25, 'tie-cord', 34],
  [33, 'tie-cross', 32],
  [38, 'tie-wrap', 38],
  [41, 'tie-knot', 33],
  [55, 'tie-cord', 46],
  [56, 'tie-hoop', 50],
  [62, 'tie-wrap', 33],
];

// the decks whose floor is not the kit's sawn boards: the landing's are old and patched, the yard's split
// bamboo
const FLOORS = [
  [0, 'floor-old-48'],
  [3, 'floor-old-64'],
  [39, 'floor-cane-48'],
  [45, 'floor-cane-32'],
];
const RIM = 7;

// under the landing's boards, from the underside of the cook's deck down
const LANDING_PILES = [at(0), 'landing-piles', -16 - POST_FOOT];

export const VILLAGE_STILTS = [
  LANDING_PILES,
  ...FLOORS.map(([block, name]) => [at(block), name, -RIM]),
  ...STRUTS,
  ...POSTS.map(([block, name, rise]) => [at(block), name, -rise - POST_FOOT]),
  ...STEPS.map(([x, name, rise]) => [x, name, -rise - POST_FOOT]),
  ...TIES.map(([block, name, foot]) => [at(block), name, -foot]),
  [at(33) - 4, 'step-sill', -3],
];
