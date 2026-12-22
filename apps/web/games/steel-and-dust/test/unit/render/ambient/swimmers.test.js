import { describe, expect, it } from 'vitest';
import { drawSwimmers, swimRow } from '../../../../src/render/scene/ambient/swimmers.js';
import { wakeDashes } from '../../../../src/render/scene/ambient/swimmer-wake.js';
import { pictureRecorder, picturesOf } from '../../../support/picture-recorder.js';

const sprites = picturesOf({ 'duck-0': [16, 10], 'duck-1': [16, 10], duckling: [8, 6] });
const colors = { glints: ['#fff', '#eee', '#ccc'] };
const lakeGame = {
  terrain: { heights: null, platforms: [], water: [{ from: 0, to: 900, level: 180, lake: true }] },
};
const duck = {
  frames: ['duck-0', 'duck-1'],
  period: 20,
  from: 100,
  to: 200,
  speed: 0.5,
  paces: true,
};

function swim(swimmer, { tick = 100, game = lakeGame, cameraX = 0 } = {}) {
  const recorder = pictureRecorder();
  const effect = { swimmers: [swimmer] };
  drawSwimmers(recorder.painter, { effect, tick, cameraX, zoneLeft: 0, sprites, game, colors });

  return recorder;
}

describe('what swims on the water', () => {
  it('lies on the water wherever that stands, its lowest rows under it', () => {
    const [body] = swim({ ...duck, sink: 3 }).drawn;

    expect(body).toMatchObject({ x: 142, y: 173, rows: 7, blend: 'source-over' });
    expect(body.y + body.height).toBe(180);
  });

  it('bobs by going deeper, its waterline still on the surface', () => {
    const feet = [0, 20, 40, 60, 80].map((later) => {
      const [body] = swim({ ...duck, sink: 3, bob: 2 }, { tick: 100 + later }).drawn;

      return [body.y + body.height, body.rows];
    });

    expect(new Set(feet.map(([row]) => row))).toEqual(new Set([180]));
    expect(new Set(feet.map(([, rows]) => rows)).size).toBeGreaterThan(1);
  });

  it('turns round to swim back', () => {
    expect(swim(duck).drawn[0].isFlipped).toBeFalsy();
    expect(swim(duck, { tick: 260 }).drawn[0].isFlipped).toBe(true);
  });

  it('is followed by its brood', () => {
    const followers = [{ frames: ['duckling'], behind: 14 }];
    const names = swim({ ...duck, followers }).drawn.map(({ name }) => name);

    expect(names).toEqual(['duck-1', 'duckling']);
  });

  it('is not drawn without water or a row of its own', () => {
    const dry = { ...lakeGame, terrain: { ...lakeGame.terrain, water: [] } };

    expect(swim(duck, { game: dry }).drawn).toEqual([]);
    expect(swimRow({ ...duck, row: 170 }, { game: dry, worldX: 10 })).toBe(170);
  });

  it('may be there only while the water lies low, fading as it climbs', () => {
    const shownFrom = (shows) => swim({ ...duck, shows }).drawn.map(({ alpha }) => alpha);

    expect(shownFrom([170, 180])).toEqual([1]);
    expect(shownFrom([170, 190])).toEqual([0.5]);
    expect(shownFrom([180, 190])).toEqual([]);
  });

  it('may swim nearer the viewer than the line of the water', () => {
    const [body] = swim({ ...duck, nearer: 12 }).drawn;

    expect(body.y + body.height).toBe(192);
  });

  it('may be lifted only a share of the way as a flood climbs over the row it had', () => {
    const feetAt = (from) => {
      const [body] = swim({ ...duck, rides: [from, 0.25] }).drawn;

      return body.y + body.height;
    };

    expect(feetAt(180)).toBe(180);
    expect(feetAt(200)).toBe(195);
    expect(feetAt(170)).toBe(180);
  });

  it('keeps to its own row on a far layer', () => {
    expect(swimRow({ parallax: 0.4, row: 150 }, { game: lakeGame, worldX: 10 })).toBe(150);
  });
});

describe('a swimmer in two parts', () => {
  const drawnPart = (part) => {
    const recorder = pictureRecorder();
    const effect = { part, swimmers: [{ ...duck, wake: 18 }] };
    const air = { effect, tick: 100, cameraX: 0, zoneLeft: 0, sprites, game: lakeGame, colors };
    drawSwimmers(recorder.painter, air);

    return [recorder.drawn.length > 0, recorder.rects.length > 0];
  };

  it('gives its body and its wake apart, so a flood may lie between them', () => {
    expect(drawnPart('body')).toEqual([true, false]);
    expect(drawnPart('wake')).toEqual([false, true]);
    expect(drawnPart(undefined)).toEqual([true, true]);
  });
});

describe("a swimmer's wake", () => {
  const swimmer = { half: 8, reach: 18, row: 180, screenX: 100, tick: 0 };

  it('trails behind the way it swims, fainter with distance', () => {
    const [line, ...right] = wakeDashes({ ...swimmer, at: { direction: 1, moves: true } });
    const [, ...left] = wakeDashes({ ...swimmer, at: { direction: -1, moves: true } });

    expect(line).toMatchObject({ x: 93, y: 180, width: 14 });
    expect(right.every(({ x, width }) => x + width <= 92)).toBe(true);
    expect(left.every(({ x }) => x >= 108)).toBe(true);
    expect(right.at(-1).strength).toBeLessThan(right[0].strength);
  });

  it('falls away toward the viewer on a flood, under the foam of its line', () => {
    const dashes = wakeDashes({ ...swimmer, spreads: true, at: { direction: 1, moves: true } });
    const rows = dashes.map(({ y }) => y);

    expect(rows[0]).toBe(182);
    expect(rows).toEqual([...rows].sort((one, other) => one - other));
    expect(rows.at(-1)).toBeGreaterThan(rows[0]);
  });

  it('is only the line round its body while it rests', () => {
    expect(wakeDashes({ ...swimmer, at: { direction: 1, moves: false } })).toHaveLength(1);
  });

  it('is drawn for one that asks', () => {
    expect(swim(duck).rects).toEqual([]);
    expect(swim({ ...duck, wake: 18 }).rects.length).toBeGreaterThan(1);
  });
});
