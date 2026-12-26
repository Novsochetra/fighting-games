import { TOSS } from './gallop-run.js';

// the stranded of the Gallop (np_gallop_people.py), each in his seven painted poses and held where he stands
// or sits
const person = (file) => ({
  file,
  frameWidth: 88,
  frameHeight: 96,
  frames: 7,
  anchorX: 44,
  anchorY: 94,
  density: 2,
});

export const GALLOP_PEOPLE_SPRITES = {
  npElder: person('np-elder.png'),
  npHatMan: person('np-hat-man.png'),
  npBoy: person('np-boy.png'),
  npPoleBoy: person('np-pole-boy.png'),
  npRower: person('np-rower.png'),
};

// where they are, by who they are: the pieces they stand on, how far along and how far its foot is
// under the water, who is there, and how far over the waterline their own feet are; the canoe's near
// side hides theirs (`over`). `feet` is where the water breaks round it all, as in gallop-fields.js
export const PERCHES = {
  elders: {
    // [piece, along, sunk, rows]: so few rows of its image in the lake leave the posts, without the
    // crossed struts and the rails over them
    under: [['pale-stage', 0, 4, 12]],
    people: [
      ['npElder', -9, -19],
      ['npHatMan', 26, -19],
    ],
    feet: [
      [-49, 6],
      [-16, 6],
      [20, 6],
      [48, 6],
    ],
  },
  boy: { under: [['pale-boy-stump', 0, 6]], people: [['npBoy', 0, -19]], feet: [[-2, 36]] },
  pair: {
    people: [
      ['npPoleBoy', -16, 0],
      ['npRower', 14, 0],
    ],
    over: [['pale-canoe', 0, 6]],
    feet: [[0, 104]],
  },
};

// how much of the way is left as they get ready, and how long they look after the basket: until it has come
// down
export const ACT = { ready: 34, thanks: TOSS.ticks };

// `THROWS` holds the basket over the head and then lets it go; `WAVES` takes an arm up and down, then
// the hands to the mouth
const THROWS = { ready: 3, thrown: 4, still: 5 };
const WAVES = [
  [0, 12],
  [1, 9],
  [0, 12],
  [1, 9],
  [2, 34],
];
const bows = (up, down) => [
  [up, 12],
  [down, 40],
  [up, 12],
];

// what each of them does, as [frame, ticks] one after the other
export const ACTS = {
  // he has nothing to give: he urges the other on, and bows lowest of all
  npElder: {
    calls: WAVES,
    ready: 3,
    thrown: 0,
    still: 4,
    thanks: [
      [4, 12],
      [5, 8],
      [6, 34],
      [5, 10],
    ],
  },
  npHatMan: { ...THROWS, calls: WAVES, thanks: bows(5, 6) },
  npBoy: { ...THROWS, calls: WAVES, thanks: bows(5, 6) },
  npRower: { ...THROWS, calls: WAVES, thanks: bows(5, 6) },
  // he keeps the canoe where it is
  npPoleBoy: {
    calls: [
      [0, 16],
      [1, 18],
      [0, 10],
      [2, 24],
      [0, 10],
      [3, 30],
    ],
    ready: 1,
    thrown: 4,
    still: 5,
    thanks: bows(5, 6),
  },
};
