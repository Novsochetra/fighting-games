import { describe, expect, it } from 'vitest';
import {
  brokenLine,
  joined,
  solidAlong,
  thingsAcross,
} from '../../../../../src/render/scene/clear-water/line-cuts.js';

// canvases that hand back one row of a picture given as text, a dot for each px seen through
function canvases() {
  const asked = [];

  const createCanvas = (width) => {
    let row = '';

    return {
      getContext: () => ({
        drawImage: (image, left, top) => {
          asked.push(top);
          row = image.rows[top];
        },

        getImageData: () => ({
          data: Array.from({ length: width * 4 }, (_, i) => (row[i >> 2] === '.' ? 0 : 255)),
        }),
      }),
    };
  };

  return { asked, createCanvas };
}

const picture = (...rows) => ({ width: rows[0].length, height: rows.length, rows });

describe('what a line of water meets', () => {
  it('is read off a picture once for each of its rows', () => {
    const { asked, createCanvas } = canvases();
    const post = picture('....####....', '..########..');
    const looker = { createCanvas, left: 9 };
    expect(solidAlong(looker, post, 0)).toEqual([{ from: 4, to: 8 }]);
    expect(solidAlong(looker, post, 0)).toEqual([{ from: 4, to: 8 }]);
    expect(solidAlong(looker, post, 1)).toEqual([{ from: 2, to: 10 }]);
    expect(solidAlong(looker, post, 2)).toEqual([]);
    expect(asked).toEqual([0, 1]);
  });

  it('meets nothing where no pixels can be read, as on a canvas that only records', () => {
    const createCanvas = () => ({
      getContext: () => ({ drawImage: () => {}, getImageData: () => 1 }),
    });

    expect(solidAlong({ createCanvas, left: 1 }, picture('####'), 0)).toEqual([]);
  });

  it('is one thing where a gap in it can hardly be seen, and none where it is a hair wide', () => {
    expect(
      joined([
        { from: 20, to: 30 },
        { from: 4, to: 10 },
        { from: 11, to: 14 },
        { from: 40, to: 41 },
      ]),
    ).toEqual([
      { from: 4, to: 14 },
      { from: 20, to: 30 },
    ]);
  });

  it('breaks the line in turn, open and met', () => {
    const things = [
      { from: -5, to: 4 },
      { from: 10, to: 20 },
    ];
    expect(brokenLine({ from: 0, to: 30 }, things)).toEqual([
      { from: 0, to: 4, meets: true },
      { from: 4, to: 10, meets: false },
      { from: 10, to: 20, meets: true },
      { from: 20, to: 30, meets: false },
    ]);
  });
});

// a stretch of ground from 100 with a post in it, a lily that sways before it, another behind it, and a
// stage of two posts
function road() {
  const { asked, createCanvas } = canvases();
  const terrain = { heights: [], platforms: [{ x: 60, y: 6, width: 12, kind: 'stage' }] };
  const canvas = picture('............', '....####....', '....####....', '............', '....');
  const lily = { ready: true, image: picture('######') };
  const live = [
    { art: lily, left: 30, top: 1, behind: false },
    { art: lily, left: 45, top: 1, behind: true },
  ];
  const laid = new Map([[100, { stretch: { from: 100 }, terrain, canvas, live, steps: null }]]);
  const stage = { ready: true, walk: 6, image: picture('............', '####....####') };
  const tiles = { createCanvas, laid, decks: { stage } };

  const across = (water, boats = []) => {
    const flood = Object.assign(water, { floats: [], level: 3, from: 0, to: 500, ...water });

    return thingsAcross(flood, { game: { terrain, tickCount: 0, boats }, tiles }, 3);
  };

  return { asked, across, laid };
}

const POST = { from: 104, to: 108 };
const LILY = { from: 30, to: 36 };
const STAGE = [
  { from: 60, to: 64 },
  { from: 68, to: 72 },
];

describe('what stands in a water', () => {
  it('is the ground’s own posts, what sways before them and its decks, a few looked at a frame', () => {
    const { asked, across } = road();
    const water = {};
    expect(across(water)).toEqual([LILY, POST]);
    expect(across(water)).toEqual([LILY, ...STAGE, POST]);
    expect(across(water)).toEqual([LILY, ...STAGE, POST]);
    expect(asked).toHaveLength(3);
  });

  it('is only what stands in that water’s own span', () => {
    expect(road().across({ from: 90 })).toEqual([LILY, POST]);
    expect(road().across({ to: 90 })).toEqual(STAGE);
  });

  it('is no ground that is still being laid, or was let go', () => {
    for (const still of [{ steps: {} }, { canvas: null }]) {
      const { across, laid } = road();
      Object.assign(laid.get(100), still);
      const water = {};
      across(water);
      expect(across(water)).toEqual(STAGE);
    }
  });

  it('is the hulls too in a lake', () => {
    const boats = [{ kind: 'ferry', x: 200.4 }];
    expect(road().across({ lake: true }, boats).at(-1).from).toBe(200);
    expect(road().across({}, boats).at(-1)).toEqual(POST);
  });

  it('is not looked for while the water is on its way to another level', () => {
    expect(road().across({ target: -20 })).toEqual([]);
  });
});
