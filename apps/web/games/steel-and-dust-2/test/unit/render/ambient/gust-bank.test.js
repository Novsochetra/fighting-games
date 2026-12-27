import { afterEach, describe, expect, it } from 'vitest';
import { GROUND_Y, VIEW_WIDTH } from '../../../../src/config.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { drawGustBank } from '../../../../src/render/scene/ambient/gust-bank.js';
import { picturesOf, pictureRecorder } from '../../../support/picture-recorder.js';

const zones = MISSIONS[0].zones;
const boss = { state: 'attack' };
const galeOf = (strength) => ({ from: 60, warn: 60, until: 160, strength, boss });
const FLAT = { heights: null, platforms: [], water: [] };
const FRAMES = [0, 1, 2, 3, 4, 5, 6, 7];
const SIZES = FRAMES.flatMap((frame) => [
  [`gust-bank-${frame}`, [232, 26]],
  [`gust-tail-${frame}`, [168, 18]],
  [`gust-low-${frame}`, [232, 9]],
  [`gust-brown-${frame}`, [232, 9]],
  [`gust-bank-honey-${frame}`, [232, 26]],
  [`gust-tail-honey-${frame}`, [168, 18]],
  [`gust-low-honey-${frame}`, [232, 9]],
  [`gust-bank-storm-turned-${frame}`, [188, 27]],
]);

function draw(tick, { gale = null, terrain = FLAT, storm = null, ...own } = {}) {
  const { painter, drawn } = pictureRecorder();
  const game = {
    ...{ tickCount: tick, missionIndex: 0, camera: { x: 0 }, stage: { zoneIndex: 0 } },
    ...{ gale, terrain, storm },
  };
  const sprites = picturesOf(Object.fromEntries(SIZES));
  drawGustBank(painter, { effect: { kind: 'gustBank', ...own }, tick, game, sprites });

  return drawn;
}

const footOf = ({ y, height }) => y + height;

describe('the bank of dust a gust drives before it', () => {
  afterEach(() => {
    delete zones[0].wind;
  });

  it('is nothing on a calm road', () => {
    expect(draw(30)).toEqual([]);
  });

  it('rolls in along the ground from the side the wind comes from', () => {
    const drawn = draw(40, { gale: galeOf(-0.4) });

    expect(drawn.length).toBeGreaterThan(0);
    expect(drawn.every(({ x }) => x > VIEW_WIDTH / 2)).toBe(true);
    expect(drawn.every((slice) => footOf(slice) === GROUND_Y + 1)).toBe(true);
  });

  it('runs on off the screen after the gale that drove it has let go', () => {
    expect(draw(170, { gale: galeOf(-0.4) }).length).toBeGreaterThan(0);
    expect(draw(700, { gale: galeOf(-0.4) })).toEqual([]);
  });

  // Bug: the same crest hung under the deck of the wall's bridge, over the open breach.
  it('keeps to the walk of a wall, spills over its end and is gone there', () => {
    zones[0].wind = { strength: -0.4, period: 300, warn: 60, gust: 100, cover: [], above: 40 };
    const walk = { x: 0, y: GROUND_Y - 72, width: 200 };
    const drawn = draw(290, { terrain: { ...FLAT, platforms: [walk] } });
    const past = drawn.filter(({ x }) => x >= 200);

    expect(drawn.filter(({ x }) => x < 200).length).toBeGreaterThan(12);
    expect(past.every(({ x }) => x < 216)).toBe(true);
    expect(past.every((slice) => footOf(slice) <= walk.y + 9)).toBe(true);
    expect(past.at(-1).height).toBeLessThan(past[0].height);
  });

  it('is only thin streaks on a deck, which has no sand and a rope to be seen', () => {
    zones[0].wind = { strength: -0.4, period: 300, warn: 60, gust: 100, cover: [], above: 40 };
    const deck = { x: -400, y: GROUND_Y - 72, width: 1200 };
    const drawn = draw(290, { terrain: { ...FLAT, platforms: [deck] } });

    expect(drawn.length).toBeGreaterThan(12);
    expect(drawn.every(({ name }) => name.startsWith('gust-low'))).toBe(true);
  });

  it('has the streaks of its own a road names, in the brown of its stones', () => {
    zones[0].wind = { strength: -0.4, period: 300, warn: 60, gust: 100, cover: [], above: 40 };
    const deck = { x: -400, y: GROUND_Y - 72, width: 1200 };
    const drawn = draw(290, { terrain: { ...FLAT, platforms: [deck] }, low: 'gust-brown' });

    expect(drawn.length).toBeGreaterThan(12);
    expect(drawn.every(({ name }) => name.startsWith('gust-brown'))).toBe(true);
  });

  it('is in the tone of a road that has banks of its own', () => {
    const drawn = draw(120, { gale: galeOf(-0.4), tone: 'honey' });

    expect(drawn.length).toBeGreaterThan(12);
    expect(drawn.every(({ name }) => name.includes('-honey-'))).toBe(true);
  });

  // a slice drawn from the other end of a picture is not turned itself, which frays every slanting edge of it
  it('has a turned picture for a gust to the right on a road that says so, and draws it whole', () => {
    const own = { tone: 'storm', turned: true };
    const drawn = draw(120, { gale: galeOf(0.4), ...own });
    const goesOn = drawn.slice(1).every(({ x, sourceX }, i) => {
      const last = drawn[i];

      return x - last.x === sourceX - last.sourceX;
    });

    expect(drawn.length).toBeGreaterThan(12);
    expect(drawn.every(({ name }) => name.includes('-storm-turned-'))).toBe(true);
    expect(goesOn).toBe(true);
    expect(draw(120, { gale: galeOf(-0.4), ...own })).toEqual([]);
  });

  // Bug: pale dust lay along the floor of the Garuda Court long after each of Krut's gales.
  it('sinks into the floor once the wind lets go, on a road that says how soon', () => {
    const highest = (tick) =>
      Math.max(0, ...draw(tick, { gale: galeOf(-0.4), settles: 40 }).map(({ height }) => height));

    expect(highest(180)).toBeGreaterThan(0);
    expect(highest(180)).toBeLessThan(highest(159));
    expect(highest(200)).toBe(0);
    expect(draw(200, { gale: galeOf(-0.4) }).length).toBeGreaterThan(0);
  });

  // Bug: in the second half of Krut's fight nobody could tell his dust devils from the dust all round them.
  it('is not there once a storm stands on a road that says so', () => {
    const storm = { left: 64, right: 84 };
    const own = { gale: galeOf(-0.4), beforeStorm: true };

    expect(draw(120, own).length).toBeGreaterThan(12);
    expect(draw(120, { ...own, storm })).toEqual([]);
    expect(draw(120, { gale: galeOf(-0.4), storm }).length).toBeGreaterThan(12);
  });

  // Bug: a line of dust ran over the block that had come down into the tunnel, right beside the beam of light.
  it('is not on a stone that came down through the roof', () => {
    zones[0].wind = { strength: -0.4, period: 300, warn: 60, gust: 100, cover: [], above: 40 };
    const fallen = { x: 180, y: GROUND_Y - 40, width: 24, kind: 'fallenBlock' };

    expect(draw(290, { terrain: { ...FLAT, platforms: [fallen] } })).toEqual([]);
  });

  // Bug: at a step of the floor the bank was cut off upright, and went on a step lower.
  it('sinks into the floor where another begins', () => {
    const step = { x: VIEW_WIDTH / 2, high: 24 };
    const heights = Array.from(
      { length: VIEW_WIDTH },
      (_, x) => GROUND_Y - (x >= step.x ? step.high : 0),
    );
    const drawn = draw(130, { gale: galeOf(-0.4), terrain: { ...FLAT, heights } });
    const tallAt = (from, to) =>
      Math.max(0, ...drawn.filter(({ x }) => x >= from && x < to).map(({ height }) => height));

    expect(tallAt(step.x + 20, step.x + 60)).toBeGreaterThan(12);
    expect(tallAt(step.x, step.x + 2)).toBeLessThan(10);
    expect(tallAt(step.x - 2, step.x)).toBeLessThan(10);
  });

  // Bug: before the step of the Garuda Court's house the bank was cut upright, and from the left base it hung over the face.
  it('thins out before every end of a floor, and hangs past none, on a road that says over how much', () => {
    const heights = Array.from({ length: VIEW_WIDTH }, (_, x) => GROUND_Y - (x >= 264 ? 8 : 0));
    const own = { gale: galeOf(-0.4), terrain: { ...FLAT, heights }, tapers: 26 };
    const tallAt = (from, to) =>
      Math.max(
        ...draw(130, own)
          .filter(({ x }) => x >= from && x < to)
          .map(({ height }) => height),
      );
    expect(tallAt(160, 230)).toBeGreaterThan(12);
    expect(tallAt(260, 268)).toBeLessThan(6);

    zones[0].wind = { strength: -0.4, period: 300, warn: 60, gust: 100, cover: [], above: 40 };
    const walk = { x: 0, y: GROUND_Y - 72, width: 200 };
    const onWalk = draw(290, { terrain: { ...FLAT, platforms: [walk] }, tapers: 26 });
    expect(onWalk.length).toBeGreaterThan(12);
    expect(onWalk.every(({ x }) => x < 200)).toBe(true);
  });

  it('is not where it pushes nobody', () => {
    zones[0].wind = { strength: 0, cover: [[200, 260]] };
    const ticks = Array.from({ length: 80 }, (_, i) => 62 + i);
    const spots = ticks.flatMap((tick) => draw(tick, { gale: galeOf(-0.4) }).map(({ x }) => x));

    expect(spots.some((x) => x > 270)).toBe(true);
    expect(spots.some((x) => x > 216 && x < 244)).toBe(false);
  });
});
