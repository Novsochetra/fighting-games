import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { COURT } from '../../../src/data/backdrops/preah-khan-court.js';
import { PREAH_KHAN } from '../../../src/data/backdrops/preah-khan.js';
import { LAKE_PROP_SETS } from '../../../src/data/lake-prop-sets.js';
import { LAKE_SPRITES } from '../../../src/data/lake-sprites.js';
import { KRUT_FX_SPRITES } from '../../../src/data/fx-sprites-krut.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { BANTEAY_SREI } from '../../../src/data/missions/specs/20-banteay-srei.js';
import { layoutMission } from '../../../src/data/missions/layout.js';
import { GROUND_Y } from '../../../src/config.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const ASSETS = join(import.meta.dirname, '../../../assets');
const picture = (file) => readPngAlpha(join(ASSETS, `${file}.png`));

const road = MISSIONS.find(({ theme }) => theme === 'preahKhan');
const court = road.zones.at(-1);
const inCourt = ({ x }) => x >= court.left - 300 && x < court.right;
const pieces = court.tiles.dress.filter(inCourt);
const named = (name) => pieces.filter((piece) => piece.name === name);
const isTerrace = ({ name }) => name === 'terrace';
const footOf = (piece) => groundAt(road.terrain, piece.x) - piece.raise;

const { ambient, phaseTwo, afterBoss } = COURT.scene;
const lights = [...ambient, ...phaseTwo, ...afterBoss].flatMap(({ lights: own = [] }) => own);

// where a picture is painted, in the world: a piece of the dressing stands on its middle
const paintedAt =
  (image, { left, top }) =>
  (x, y) =>
    x >= left &&
    x < left + image.width &&
    y >= top &&
    y < top + image.height &&
    image.alpha(x - left, y - top) > 0;

function wallAt() {
  const wall = named('garuda-wall')[0];
  const image = picture('backdrops/preah-khan/court/garuda-wall');
  const box = { left: wall.x - image.width / 2, top: footOf(wall) - image.height };

  return { image, box, isStone: paintedAt(image, box) };
}

function stoneKrutAt({ x, y }) {
  const { anchorX, anchorY } = KRUT_FX_SPRITES.krutStonePainted;

  return paintedAt(picture('sprites/fx/krutStonePainted'), { left: x - anchorX, top: y - anchorY });
}

// every open pixel of the wall that hangs together with this one
function holeAround(start, { image, box, isStone }) {
  const isInside = ([x, y]) =>
    x >= box.left && x < box.left + image.width && y >= box.top && y < box.top + image.height;
  const found = new Map([[String(start), start]]);
  for (const [x, y] of found.values()) {
    [
      [x - 1, y],
      [x + 1, y],
      [x, y - 1],
      [x, y + 1],
    ]
      .filter((spot) => isInside(spot) && !isStone(...spot))
      .forEach((spot) => found.set(String(spot), spot));
  }

  return [...found.values()];
}

const lightOf = ([red, green, blue]) => 0.299 * red + 0.587 * green + 0.114 * blue;

// the lightest of a picture's first three rows, 0 to 255: its upper edge
function edgeLight(file) {
  const image = picture(`backdrops/preah-khan/court/${file}`);
  const columns = Array.from({ length: image.width }, (_, x) => x);
  const lightOfRow = (y) => {
    const painted = columns.filter((x) => image.alpha(x, y));

    return painted.reduce((sum, x) => sum + lightOf(image.rgb(x, y)), 0) / painted.length;
  };

  return Math.max(...[0, 1, 2].map(lightOfRow));
}

const bossWave = (more) =>
  layoutMission({ ...BANTEAY_SREI, zones: [{ boss: 'krut', ground: [[-300, 0]], ...more }] }, 0)
    .zones[0].waves[0];

describe('the Garuda Court', () => {
  it('has Krut come out of the sun on the right, and other bosses as they always did', () => {
    expect(court.waves[0]).toMatchObject({ kinds: ['krut'], from: 'right' });
    expect(bossWave({ bossFrom: 'left' }).from).toBe('left');
    expect(bossWave({}).from).toBeUndefined();
  });

  it('stands the pedestal, the hole in the shape of him and his niche on one line', () => {
    const { x, y } = court.niche;
    const columns = holeAround([x, y - 60], wallAt()).map(([column]) => column);

    expect(named('pedestal-painted')[0].x).toBe(x);
    expect(Math.abs((Math.min(...columns) + Math.max(...columns)) / 2 - x)).toBeLessThan(4);
    expect(court.perches.find(({ high }) => !high)).toMatchObject({ x, y });
    expect(GROUND_Y - y).toBe(36);
  });

  it('has a hole that Krut as stone closes to the last pixel', () => {
    const { niche } = court;
    const isKrut = stoneKrutAt(niche);
    const hole = holeAround([niche.x, niche.y - 60], wallAt());

    expect(hole.length).toBeGreaterThan(2000);
    expect(hole.filter(([x, y]) => !isKrut(x, y))).toEqual([]);
  });

  it('has a stone to hide behind on each of his shelters', () => {
    const middles = [named('cornice-fallen')[0].x, named('stump-broad')[0].x];
    expect(court.shelters.map(([from, to]) => (from + to) / 2)).toEqual(middles);
  });

  // Bug: up to six mynas sat on one screen, two of them in one pose.
  it('has three mynas at the most, never two in one pose or in one turned over', () => {
    const birds = pieces.filter(({ name }) => /\bmyna\b/.test(name));
    const looks = birds.map(({ name }) => PREAH_KHAN.dress[name]);
    const poseOf = ({ frames, bolts }, tick) => {
      const file = frames[Math.floor(tick / bolts.restPeriod) % bolts.rests];

      return ['looks', 'picks'].find((pose) => file.endsWith(pose)) ?? 'stands';
    };

    expect(birds).toHaveLength(3);
    for (let tick = 0; tick < 400; tick += 17) {
      expect(new Set(looks.map((look) => poseOf(look, tick))).size).toBe(3);
    }
  });

  it('stands the wall with its guardians and its hole behind one plinth that stands on the floor', () => {
    const [wall, plinth] = ['garuda-wall', 'plinth-painted'].map((name) => named(name)[0]);
    const [low, high] = [plinth, wall].map((piece) => GROUND_Y - footOf(piece));
    expect([low, high]).toEqual([2, 36]);
    expect(pieces.indexOf(plinth)).toBeGreaterThan(pieces.indexOf(wall));
  });

  // Bug: the way in was of older pictures, cut off upright where the painted wall began, and a pixel before the screen
  // locks a strip of them stood at its left edge.
  it.each([
    ['wall-west', 'garuda-wall'],
    ['plinth-way', 'plinth-painted'],
    ['terrace', 'floor-painted'],
  ])('goes on to the left of the painted screen: %s ends where %s begins', (name, next) => {
    const [west] = named(name);
    const { width, height } = picture(`backdrops/preah-khan/court/${name}`);

    expect(west.x + width).toBe(court.left);
    expect(width).toBeGreaterThan(100);
    const own = picture(`backdrops/preah-khan/court/${next}`);
    const tops = [footOf(west) - height, footOf(named(next)[0]) - own.height];
    expect(tops[0]).toBeLessThanOrEqual(tops[1] + 1);
  });

  // Bug: the last stone of the broken wall was a little larger than the crate before it, and framed it like a halo.
  it('has the broken end of its wall begin behind the crate on the terrace, not round it', () => {
    const [crate] = road.crates.filter(inCourt);
    const { frameWidth, frameHeight, anchorX } = LAKE_SPRITES.pkBreakables;
    const sheet = picture('sprites/lake/pk-breakables');
    const [whole] = LAKE_PROP_SETS.preahKhan.crate;
    const isCrate = (column) => sheet.alpha(whole * frameWidth + column, frameHeight / 2) > 0;
    const columns = Array.from({ length: frameWidth }, (_, column) => column).filter(isCrate);
    const [left, right] = [columns[0], columns.at(-1)].map((column) => crate.x - anchorX + column);
    const end = named('wall-west')[0].x;

    expect(end).toBeGreaterThan(left + 4);
    expect(end).toBeLessThan(right - 4);
  });

  // Bug: pedestal, stump and plinth had the same row of light along their edge as the floor, and a hero fell through them.
  it.each(['plinth-painted', 'pedestal-painted', 'stump-broad'])(
    'has no row of light along the upper edge of %s, as only a floor has',
    (name) => {
      expect(edgeLight(name)).toBeLessThan(edgeLight('floor-painted') - 45);
    },
  );

  it('has nothing the villagers brought him before the painted wall', () => {
    expect(['ledge-lamps', 'marigold', 'oil-lamps'].flatMap(named)).toEqual([]);
  });

  it('has the sun of its floor in the paint, so no light of the floor lies over a fighter', () => {
    expect(lights).not.toEqual([]);
    expect(lights.filter(({ name }) => name.startsWith('pool-'))).toEqual([]);
    expect(COURT.fx).not.toContain('pool-court');
  });

  it('has the moat lay the terrace on the very spot where the court lays it', () => {
    const laid = road.zones.slice(-2).flatMap(({ tiles }) => tiles.dress.filter(isTerrace));
    expect(laid).toHaveLength(2);
    expect([laid[0].x, footOf(laid[0])]).toEqual([laid[1].x, footOf(laid[1])]);
  });
});
