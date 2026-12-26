import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../src/render/painter.js';
import { drawSinking, sunkShare } from '../../../../src/render/ride/raft-sinks.js';
import { boundsOf } from '../fx/fx-recorder.js';

const SINKS = {
  ...{ after: 10, ticks: 100, rows: 118, under: 32, line: 129, rings: [20] },
  ...{ tips: 16, drifts: 26 },
};
const TOP = 38;
const piece = (width, height) => ({ ready: true, image: { width, height } });
const raft = piece(100, 65);
const paving = piece(112, 80);
const art = {
  carrier: { sinks: SINKS, top: TOP, frames: [{ picture: raft }] },
  opening: { curb: paving },
};
const spot = { x: 8, width: 100, floor: 136 };

// `into` is how many ticks of the boss's coming have gone
const gameWith = ({ into = null, waveIndex = 0, spawnQueue = [] } = {}) => ({
  tickCount: 0,
  stage: { waveIndex, spawnQueue },
  boss: into === null ? null : { def: { surfaces: { ticks: 170 } }, surfacing: 170 - into },
});

function drawn(game, own = {}) {
  const pictures = [];
  const laps = [];
  const context = {
    save: () => {},

    restore: () => {
      context.globalAlpha = 1;
    },

    globalAlpha: 1,
    fillRect: (x, y, width, height) => laps.push({ x, y, width, height }),

    drawImage: (image, ...box) => {
      const isPart = box.length > 2;
      const [x, y] = isPart ? box.slice(4) : box;
      const [wide, tall] = isPart ? box.slice(2, 4) : [image.width, image.height];
      pictures.push({ image, x, y, wide, tall, alpha: context.globalAlpha });
    },
  };
  const handled = drawSinking(createPainter(context), { game, art, spot, fx: {}, ...own });

  return { handled, pictures, laps };
}

const raftOf = (pictures) => pictures.filter(({ image }) => image === raft.image);
const topOfRaft = (pictures) => Math.min(...raftOf(pictures).map(({ y }) => y));

describe('the raft that carried the heroes up', () => {
  it('lies in the lake behind the paving till the boss comes in under it', () => {
    for (const game of [gameWith({ waveIndex: -1 }), gameWith({ into: 5 })]) {
      expect(sunkShare(game, art.carrier)).toBe(0);

      const { handled, pictures } = drawn(game);
      expect(handled).toBe(true);
      expect(pictures).toEqual([
        { image: raft.image, x: spot.x, y: spot.floor - TOP, wide: 100, tall: 65, alpha: 1 },
        { image: paving.image, x: 2, y: spot.floor, wide: 112, tall: 80, alpha: 1 },
      ]);
    }
  });

  it('leaves what has grown over the paving before it', () => {
    const roots = piece(34, 18);
    const grown = [{ name: 'roots', at: -24, y: 118 }];
    const overgrown = { ...art, carrier: { ...art.carrier, sinks: { ...SINKS, grown } } };
    const { pictures } = drawn(gameWith({ waveIndex: -1 }), { art: overgrown, fx: { roots } });

    expect(pictures[pictures.length - 1]).toMatchObject({ image: roots.image, x: -16, y: 118 });
  });

  it('wets the paving’s edge with a few strokes, and foams over it as it slips in', () => {
    const lapsAt = (into) => drawn(gameWith({ into })).laps;
    const wide = (laps) => laps.reduce((sum, { width }) => sum + width, 0);
    const [rests, slips] = [lapsAt(5), lapsAt(30)];

    expect(rests.every(({ y }) => y === spot.floor - 1)).toBe(true);
    expect(wide(rests)).toBeGreaterThan(0);
    expect(wide(rests)).toBeLessThan(spot.width / 4);
    expect(wide(slips)).toBeGreaterThan(wide(rests) * 2);
    expect(boundsOf(slips).top).toBeLessThan(spot.floor - 2);
  });

  it('goes down slowly and then faster, dimmed where it is under the lake behind the arches', () => {
    const [early, half, late] = [30, 60, 90].map((into) => drawn(gameWith({ into })).pictures);
    const line = spot.floor + SINKS.under;

    expect(topOfRaft(early)).toBeGreaterThan(spot.floor - TOP);
    expect(topOfRaft(late) - topOfRaft(half)).toBeGreaterThan(topOfRaft(half) - topOfRaft(early));
    for (const { y, tall, alpha } of [early, half, late].flatMap(raftOf)) {
      expect(alpha < 1).toBe(y >= line);
      expect(alpha < 1 || y + tall <= line).toBe(true);
    }

    expect(late.at(-1).image).toBe(paving.image);
  });

  it('tips its far end up and slides back from the hero, whole in every strip', () => {
    const { pictures } = drawn(gameWith({ into: 60 }));
    const strips = raftOf(pictures);
    const near = strips.filter(({ x }) => x === strips[0].x);
    const far = strips.filter(({ x }) => x === strips.at(-1).x);

    expect(strips[0].x).toBeLessThan(spot.x);
    expect(far[0].y).toBeLessThan(near[0].y - SINKS.tips / 2);
    for (const strip of [near, far]) {
      expect(strip.reduce((sum, { tall }) => sum + tall, 0)).toBe(raft.image.height);
    }
  });

  it('may be taken out over the open lake, the other way, its laps with it', () => {
    const out = {
      ...art,
      carrier: { ...art.carrier, sinks: { ...SINKS, tips: -16, drifts: -42 } },
    };
    const { pictures, laps } = drawn(gameWith({ into: 60 }), { art: out });
    const strips = raftOf(pictures);

    expect(strips[0].x).toBeGreaterThan(spot.x);
    expect(strips[0].y).toBeLessThan(strips.at(-1).y);
    expect(boundsOf(laps).left).toBeGreaterThan(spot.x);
  });

  it('loses the flame of its lamp to the lake, and a last smoke stands where it was', () => {
    const [unlit, smoke] = [piece(100, 65), piece(12, 16)];
    const quench = { from: 0.24, lamp: [20, 11], smoke: ['smoke-0', 'smoke-1'], ticks: 9 };
    const carrier = { ...art.carrier, picture: unlit, sinks: { ...SINKS, quench } };
    const own = { art: { ...art, carrier }, fx: { 'smoke-0': smoke, 'smoke-1': smoke } };
    const seenAt = (into) => drawn(gameWith({ into }), own).pictures.map(({ image }) => image);

    expect(seenAt(20)).toContain(raft.image);
    expect(seenAt(20)).not.toContain(smoke.image);
    expect(seenAt(36)).toContain(unlit.image);
    expect(seenAt(36)).not.toContain(raft.image);
    expect(seenAt(36)).toContain(smoke.image);
    expect(seenAt(70)).not.toContain(smoke.image);
  });

  it('leaves the road as it is while the boss fights and after it is beaten', () => {
    for (const game of [gameWith({ into: 170 }), gameWith()]) {
      expect(drawn(game)).toEqual({ handled: true, pictures: [], laps: [] });
    }
  });

  it('leaves every other carrier where it set the heroes down', () => {
    expect(sunkShare(gameWith({ into: 170 }), {})).toBe(0);
    expect(sunkShare(gameWith({ into: 170 }))).toBe(0);
    expect(drawSinking({}, { game: gameWith(), art: { carrier: {} }, spot, fx: {} })).toBe(false);
  });
});
