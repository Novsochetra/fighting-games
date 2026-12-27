import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../../src/config.js';
import { COURT } from '../../../../src/data/backdrops/preah-khan-court.js';
import { drawFogTide } from '../../../../src/render/scene/ambient/fog-tide.js';
import { BANK_FRAMES, BLOWN_FRAMES } from '../../../../src/render/scene/ambient/storm-bank.js';
import { eyeAt } from '../../../../src/render/scene/ambient/storm-eyes.js';
import { STORM_FALL } from '../../../../src/sim/bosses/storm-front.js';
import { picturesOf, pictureRecorder } from '../../../support/picture-recorder.js';
import { readPngAlpha } from '../../../support/png-alpha.js';

const FLOOR = join(
  import.meta.dirname,
  '../../../../assets/backdrops/preah-khan/court/floor-painted.png',
);
// how far the picture of the floor goes down under the road's line
const FLOOR_UNDER = 32;
const rowsOf = ({ height }) => Array.from({ length: height }, (_, y) => y);
const WIDE = 192;
const FACE = 80;
const BANK = [WIDE * BANK_FRAMES, 216];
const BLOWN = [WIDE * BLOWN_FRAMES, 216];
const frames = (name, count, size) =>
  Object.fromEntries(Array.from({ length: count }, (_, i) => [`${name}-${i}`, size]));
const sprites = picturesOf({
  'storm-right': BANK,
  'storm-left': BANK,
  'storm-right-blown': BLOWN,
  'storm-left-blown': BLOWN,
  ...frames('krut-shade', 5, [300, 300]),
  ...frames('storm-burst', 6, [88, 54]),
  ...frames('storm-burst-b', 6, [88, 54]),
  ...frames('krut-glint-0', 2, [96, 96]),
  ...frames('krut-glint-3', 2, [96, 96]),
});

function draw(own, tick = 0, { floors, noted = [] } = {}) {
  const { painter, drawn } = pictureRecorder();
  const notes = ['beginPath', 'rect', 'clip', 'drawImage'].map((name) => {
    const before = painter.context[name]?.bind(painter.context);

    return [name, (...args) => (noted.push([name, ...args]), before?.(...args))];
  });
  Object.assign(painter.context, Object.fromEntries(notes));
  const game = { tickCount: 0, camera: { x: 1000 }, fighters: [], ...own };
  const effect = { kind: 'fogTide', storm: true, floors };
  drawFogTide(painter, { effect, tick, cameraX: 0, colors: {}, game, sprites });

  return drawn;
}

const names = (drawn) => drawn.map(({ name }) => name);

describe("a boss's storm at the ends of his court", () => {
  it('is not there on a clear day, or on the title', () => {
    expect(draw({})).toEqual([]);
    expect(draw({ storm: { left: 0, right: 0 } })).toEqual([]);
  });

  it('stands as wide at either end as the sim says, the left a storm of its own', () => {
    const drawn = draw({ storm: { left: 64, right: 120 } });

    expect([...new Set(names(drawn))]).toEqual(['storm-left', 'storm-right']);
    for (const [name, width] of [
      ['storm-left', 64],
      ['storm-right', 120],
    ]) {
      const [bank] = drawn.filter((one) => one.name === name);

      expect(bank).toMatchObject({ x: 384 - width - FACE, width: WIDE, rows: 216, alpha: 1 });
    }
  });

  it('rolls: every picture of its strip plays in turn', () => {
    const seen = Array.from({ length: 120 }, (_, tick) => {
      const [bank] = draw({ storm: { left: 0, right: 120 } }, tick);

      return bank.sourceX / WIDE;
    });
    const turns = seen.filter((at, i) => at !== seen[i - 1]);

    expect(new Set(seen).size).toBe(BANK_FRAMES);
    expect(turns.slice(0, BANK_FRAMES)).toEqual([...turns.slice(0, BANK_FRAMES)].sort());
  });

  it('is blown away as he falls: each wall goes through its last pictures once, whole, out past the side', () => {
    const wallAt = (fallen) =>
      draw({ storm: { left: 0, right: 120, fallen } }).filter(({ name }) =>
        name.startsWith('storm-right'),
      );
    const seen = Array.from({ length: STORM_FALL - 1 }, (_, i) => wallAt(i + 1));

    expect(new Set(seen.flatMap(names))).toEqual(new Set(['storm-right-blown']));
    expect(seen.every((walls) => walls.every(({ rows }) => rows === 216))).toBe(true);

    const dense = seen.map((walls) => walls.at(-1));
    const pictures = dense.map(({ sourceX }) => sourceX / WIDE);
    expect(pictures).toEqual([...pictures].sort((first, second) => first - second));
    expect(new Set(pictures).size).toBe(BLOWN_FRAMES);
    expect(dense.at(-1).x).toBeGreaterThan(dense[0].x + 40);
  });

  it('shows his shape, and his own gold that kindles in it, one beat of his wings before he comes', () => {
    const eyes = { x: 1300, y: 110, from: 0, until: 60 };
    const at = (tickCount) =>
      draw({ tickCount, stormEyes: eyes, storm: { left: 0, right: 84 } }).slice(1);

    expect(names(at(6))).toEqual(['krut-shade-4']);
    expect(names(at(10))).toEqual(['krut-shade-0', 'krut-glint-0-0']);
    expect(names(at(50))[0]).toBe('krut-shade-3');
    // no picture of him is ever half clear
    expect(at(10)[0]).toMatchObject({ blend: 'source-over', alpha: 1 });
    expect(at(10)[1]).toMatchObject({ width: 48, height: 48, blend: 'source-over' });
    expect(['krut-glint-3-0', 'krut-glint-3-1']).toContain(names(at(50))[1]);
    expect(at(60)).toEqual([]);
  });
});

// Bug: the storm lay over the floors at both ends of the court and ended there on a level line.
describe('a storm on a road that names its floors', () => {
  const floors = [
    [0, 166],
    [42, 182],
    [264, 174],
  ];
  const storm = { left: 64, right: 84 };

  it('stands behind their slabs, each as high as it is', () => {
    const noted = [];
    draw({ storm }, 0, { floors, noted });

    expect(noted.slice(0, 5)).toEqual([
      ['beginPath'],
      ['rect', 0, 0, 42, 166],
      ['rect', 42, 0, 222, 182],
      ['rect', 264, 0, 120, 174],
      ['clip'],
    ]);
    expect(noted.slice(5).map(([name]) => name)).toEqual(['drawImage', 'drawImage']);
  });

  it('is cut nowhere on any other road', () => {
    const noted = [];
    draw({ storm }, 0, { noted });

    expect(noted.map(([name]) => name)).toEqual(['drawImage', 'drawImage']);
  });

  it('names those of the Garuda Court as its picture has them', () => {
    const { floors: slabs } = COURT.scene.ambient.find((effect) => effect.storm);
    const image = readPngAlpha(FLOOR);
    const upperEdge = (x) =>
      GROUND_Y + FLOOR_UNDER - image.height + rowsOf(image).find((y) => image.alpha(x, y) > 0);

    for (const [i, [from, row]] of slabs.entries()) {
      const to = slabs[i + 1]?.[0] ?? image.width;
      expect(upperEdge(from)).toBe(row);
      expect(upperEdge(to - 3)).toBe(row);
    }
  });
});

describe('where he is seen in the dust', () => {
  const WING = 50;

  it('is so deep in it that the wing on the open side is not cut', () => {
    for (const width of [40, 64, 84]) {
      expect(eyeAt(30, { left: width, right: 0 }) + WING).toBeLessThanOrEqual(width + 8);
      expect(eyeAt(354, { left: 0, right: width }) - WING).toBeGreaterThanOrEqual(384 - width - 8);
    }
  });

  it('is where he comes out if the dust is wide enough, or there is none', () => {
    expect(eyeAt(30, { left: 120, right: 120 })).toBe(30);
    expect(eyeAt(354, { left: 120, right: 120 })).toBe(354);
    expect(eyeAt(30, null)).toBe(30);
    expect(eyeAt(354, null)).toBe(354);
  });
});

describe('the dust thrown out of the front', () => {
  const thrownBy = (fighter) => {
    const at = (tick, x) => {
      fighter.x = x;
      const drawn = draw({ storm: { left: 64, right: 0 }, fighters: [fighter] }, tick);

      return drawn.filter(({ name }) => name.startsWith('storm-burst'));
    };

    return at;
  };

  it('starts where somebody goes through it, and stays there', () => {
    const at = thrownBy({ x: 1050, y: 184, state: 'idle' });

    expect(at(110, 1050)).toEqual([]);
    const [thrown] = at(111, 1080);
    expect(thrown.name).toBe('storm-burst-0');

    const [later] = at(120, 1200);
    expect(later).toMatchObject({ name: 'storm-burst-2', x: thrown.x, y: thrown.y });
    expect(at(160, 1200)).toEqual([]);
  });

  it('gives a boss two, and no two of them are twins', () => {
    const at = thrownBy({ x: 1050, y: 184, state: 'idle', scale: 1.5 });
    at(310, 1050);

    expect(names(at(311, 1080))).toEqual(['storm-burst-0']);
    const [first, second] = at(322, 1100);
    expect(names([first, second])).toEqual(['storm-burst-2', 'storm-burst-b-1']);
    expect(second.x).not.toBe(first.x);
    expect(second.y).toBeLessThan(first.y);
  });
});
