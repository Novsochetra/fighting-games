import { describe, expect, it } from 'vitest';
import { SteadyPace } from '../../../src/view/steady-pace.js';

const FULL = { drawFar: 1, quality: 1 };

// plays for some seconds, with frames as long as `costs` says the options make them
function play(
  seconds,
  costs,
  { pace = new SteadyPace(), options = { ...FULL }, scene = 'ground' } = {},
) {
  for (let time = 0; time < seconds; time += costs(options)) {
    Object.assign(options, pace.watch(costs(options), scene, options));
  }

  return { pace, options };
}

describe('the picture given up for a steady pace', () => {
  it('is left whole while frames come on time', () => {
    expect(play(60, () => 1 / 60).options).toEqual(FULL);
  });

  it('shrinks until frames come on time', () => {
    const { options } = play(60, ({ quality }) => (quality > 0.75 ? 1 / 35 : 1 / 60));
    expect(options.quality).toBeCloseTo(0.7);
  });

  it('comes back whole on a phone that never shows more than 30 frames a second', () => {
    expect(play(60, () => 1 / 30).options).toEqual(FULL);
  });

  it('keeps a step that helped and takes back the one after it that did not', () => {
    const { options } = play(60, ({ drawFar }) => (drawFar > 0.75 ? 1 / 25 : 1 / 32));
    expect(options.drawFar).toBeLessThanOrEqual(0.7);
    expect(options.quality).toBe(1);
  });

  it('never goes under half', () => {
    const { options } = play(200, ({ drawFar, quality }) => 0.03 + 0.05 * drawFar * quality);
    expect(options.quality).toBeGreaterThanOrEqual(0.5);
    expect(options.drawFar).toBeGreaterThanOrEqual(0.5);
  });

  it('is tried once in each scene', () => {
    const { pace, options } = play(60, () => 1 / 30);
    expect(pace.useless.size).toBe(2);
    play(60, () => 1 / 30, { pace, options, scene: 'orbit' });
    expect(pace.useless.size).toBe(4);
  });

  it('leaves alone a setting the player changed meanwhile', () => {
    const { pace, options } = play(6, () => 1 / 30);
    expect(options.drawFar).toBe(0.7);
    options.drawFar = 1.4;
    play(5, () => 1 / 30, { pace, options });
    expect(options.drawFar).not.toBe(1);
  });
});
