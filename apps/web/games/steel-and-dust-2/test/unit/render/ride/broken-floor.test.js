import { describe, expect, it } from 'vitest';
import {
  drawBrokenFloor,
  drawDroppedFloor,
  pieceAt,
} from '../../../../src/render/ride/broken-floor.js';

const BRACE = 48;
const spot = { x: 300, width: 80, floor: 168 };
const picture = (name, width) => ({ ready: true, image: { name, width, height: 20 } });
const breaks = {
  pieces: [
    {
      ...{ picture: picture('left', 30), x: -40, rise: 2 },
      ...{ from: 0.2, sinks: 6, tilt: 2, falls: 1 },
    },
    {
      ...{ picture: picture('right', 50), x: -10, rise: 2 },
      ...{ from: 0.5, sinks: 3, tilt: -1, falls: 0.8 },
    },
  ],
  puffs: [picture('puff', 14)],
};

function drawn({ time = null, feet = [], lit = false, tick = 60 }) {
  const calls = { pictures: [], grains: [] };
  const painter = {
    context: { drawImage: (image, ...args) => calls.pictures.push([image.name, ...args]) },
    use: () => painter,
    rect: (...args) => calls.grains.push(args) && painter,
  };
  const hole = { picture: picture('hole', 96), rise: 8 };
  const ride = time === null ? null : { time, brace: BRACE };
  const look = { lit, tick, colors: { dust: 'dust', crumb: 'crumb' } };
  drawBrokenFloor(painter, { breaks, hole, spot, ride, feet, look });

  return calls;
}

const topsOf = ({ pictures }, wanted) =>
  pictures.filter(([name]) => name === wanted).map((args) => args.at(-3));

describe('a floor that gives in pieces of its own', () => {
  it('lies whole over its hole while the heroes walk up to it', () => {
    const calls = drawn({});

    expect(topsOf(calls, 'hole')).toEqual([]);
    expect(topsOf(calls, 'left')).toEqual([166]);
    expect(topsOf(calls, 'right')).toEqual([166]);
  });

  it('lets each piece down by its own rows, with the hole behind them', () => {
    const { pictures } = drawn({ time: BRACE - 1, feet: [] });
    const [left, right] = breaks.pieces.map((piece) =>
      pieceAt(piece, { ride: { time: BRACE, brace: BRACE }, held: false }),
    );

    expect(pictures[0][0]).toBe('hole');
    expect([left.down, right.down]).toEqual([6, 3]);
    expect([left.tilt, right.tilt]).toEqual([2, -1]);
  });

  it('keeps the piece under a hero at his feet until there is no floor left', () => {
    const under = drawn({ time: BRACE - 1, feet: [318] });

    expect(topsOf(under, 'left')).toEqual([166]);
    expect(Math.min(...topsOf(under, 'right'))).toBeGreaterThan(166);
  });

  it('draws every pixel of a tilted piece once, never scaled', () => {
    const slices = drawn({ time: BRACE - 1 }).pictures.filter(([name]) => name === 'left');

    expect(slices.length).toBeGreaterThan(1);
    expect(slices.reduce((sum, [, , , width]) => sum + width, 0)).toBe(30);
    slices.forEach(([, , , width, height, , , wide, tall]) => {
      expect([wide, tall]).toEqual([width, height]);
    });
  });

  it('leaves nothing but its hole in the zone once its pieces have dropped', () => {
    const calls = drawn({ time: BRACE + 40 });

    expect(calls.pictures.map(([name]) => name)).toEqual(['hole']);
    expect(calls.grains).toEqual([]);
  });
});

describe('the pieces that drop out of the zone', () => {
  function dropped(since, scroll) {
    const drawnPieces = [];
    const context = {
      ...{ save: () => {}, restore: () => {}, setTransform: () => {} },
      drawImage: (image, ...args) => drawnPieces.push([image.name, ...args]),
    };
    const hero = { x: 1018, side: 'player' };
    const game = {
      ...{ player: hero, fighters: [hero], stage: { zoneIndex: 0 }, mode: 'play' },
      camera: { shakeTime: 0, kickX: 0, kickY: 0, zoom: { time: 0, x: 0, y: 0 } },
    };
    const mission = { zones: [{ exit: { x: 260, width: 80 } }] };
    const ride = {
      ...{ time: BRACE + since, brace: BRACE },
      ...{ carrier: { x: 960 }, from: { floor: 168 } },
    };
    const zone = { cameraX: 0, offsetY: -scroll };
    drawDroppedFloor(
      { context },
      { scene: { game, mission }, ride, art: { breaks }, zone, scroll },
    );

    return drawnPieces;
  }

  it('go down with the ride, a little ahead of the heroes, over the edge of the old screen', () => {
    const heights = [
      [4, 20],
      [12, 120],
      [20, 300],
    ].map(([since, scroll]) => {
      const tops = dropped(since, scroll).map((args) => args.at(-3) - scroll);

      return Math.min(...tops);
    });

    expect(heights[0]).toBeGreaterThan(166);
    expect(heights[1]).toBeGreaterThan(heights[0]);
    expect(heights[2]).toBeGreaterThan(216);
  });

  it('are drawn by the zone, not here, until they drop, and by nobody once they are out of sight', () => {
    expect(dropped(0, 0)).toEqual([]);
    expect(dropped(90, 700)).toEqual([]);
  });
});

describe('the dust of such a floor', () => {
  const puffsOver = (state) => {
    let seen = 0;
    for (let tick = 0; tick < 400; tick++) {
      seen += topsOf(drawn({ ...state, tick }), 'puff').length;
    }

    return seen;
  };

  it('comes oftener once it waits for the heroes, and oftenest as it gives', () => {
    const [still, lit, giving] = [{}, { lit: true }, { time: 10 }].map(puffsOver);

    expect(still).toBeGreaterThan(0);
    expect(lit).toBeGreaterThan(still);
    expect(giving).toBeGreaterThan(lit);
  });

  it('is of grains one to three pixels wide', () => {
    const grains = [10, 30, BRACE, BRACE + 6, BRACE + 20].flatMap(
      (time) => drawn({ time, tick: time }).grains,
    );

    expect(grains.length).toBeGreaterThan(20);
    grains.forEach(([, , width, height]) => {
      expect(width).toBe(height);
      expect(width).toBeGreaterThanOrEqual(1);
      expect(width).toBeLessThanOrEqual(3);
    });
  });
});
