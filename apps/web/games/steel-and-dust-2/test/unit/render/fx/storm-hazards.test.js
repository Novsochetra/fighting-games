import { describe, expect, it } from 'vitest';
import { FX_SPRITES } from '../../../../src/data/fx-sprites.js';
import { drawDustDevil } from '../../../../src/render/fx/storm-hazards.js';
import { DEVIL_FADE, DEVIL_GROW } from '../../../../src/sim/hazards/dust-devils.js';

const END = 120;

function drawnOf(devil) {
  const drawn = [];
  const context = {
    save() {},

    restore() {},

    translate() {},

    scale() {},

    drawImage: (image, sx, ...args) =>
      drawn.push([image.name, Math.floor(sx / FX_SPRITES[image.name].frameWidth), args[3]]),
  };
  const names = ['tornado', 'krutDustDevil', 'krutDustDevilB'];
  const sheets = {
    images: Object.fromEntries(names.map((name) => [name, { name }])),
    ready: Object.fromEntries(names.map((name) => [name, true])),
    tints: null,
  };
  drawDustDevil({ context, alpha() {} }, { x: 50, y: 184, endAt: END, ...devil }, sheets);

  return drawn;
}

const frameOf = (devil) => drawnOf(devil)[0];

const spun = (look) =>
  new Set(
    Array.from({ length: END - DEVIL_GROW }, (_, i) => frameOf({ look, time: DEVIL_GROW + i })[1]),
  );

describe('a boss dust devil', () => {
  it('is the storm funnel, unless its move asks for the column of blown sand', () => {
    expect(frameOf({ time: 40 })[0]).toBe('tornado');
    expect(frameOf({ time: 40, look: 'bedDevil' })[0]).toBe('krutDustDevil');
  });

  it.each([
    [undefined, { rises: 3, turns: 3, goes: 2 }],
    ['bedDevil', { rises: 6, turns: 8, goes: 6 }],
    ['bedDevilB', { rises: 6, turns: 8, goes: 6 }],
  ])('rises, turns through every frame its strip has for that, and goes (%s)', (look, strip) => {
    const { rises, turns, goes } = strip;
    const { name, last } = { name: frameOf({ look, time: 0 })[0], last: rises + turns + goes - 1 };

    expect(frameOf({ look, time: 0 })[1]).toBe(0);
    expect([...spun(look)]).toEqual(Array.from({ length: turns }, (_, i) => rises + i));
    expect(frameOf({ look, time: END })[1]).toBe(rises + turns);
    expect(frameOf({ look, time: END + DEVIL_FADE - 1 })[1]).toBe(last);
    expect(FX_SPRITES[name].frames).toBe(last + 1);
  });

  // the frames that blow a pillar away were painted out of the first of its turn
  it.each(['bedDevil', 'bedDevilB'])('ends a full life on a whole turn (%s)', (look) => {
    const [endAt, lastOfTurn] = [300, 13];

    expect(frameOf({ look, time: DEVIL_GROW, endAt })[1]).toBe(6);
    expect(frameOf({ look, time: endAt - 1, endAt })[1]).toBe(lastOfTurn);
  });

  // Bug: the two of a gale stood side by side as twins, upright as posts.
  it('turns out of step with its twin, and leans the way it goes', () => {
    const [first, second] = ['bedDevil', 'bedDevilB'].map((look) => frameOf({ look, time: 60 }));
    const leftOf = ([, , left]) => left;
    const bands = drawnOf({ look: 'bedDevil', time: 60, vx: 0.6 }).slice(0, -1);

    expect(second[0]).toBe('krutDustDevilB');
    expect(second[1]).not.toBe(first[1]);
    expect(leftOf(bands[0])).toBeGreaterThan(leftOf(bands.at(-1)));
  });
});
