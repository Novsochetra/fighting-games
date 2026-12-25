import { describe, expect, it } from 'vitest';
import { cuesBetween } from '../../../src/sound/cues.js';
import { loopLevels } from '../../../src/sound/mix.js';
import { readScene } from '../../../src/sound/scene.js';

const gameWith = ({ mode = 'ground', ground = {}, held = [], speed = 0, now = 4400 } = {}) => ({
  mode,
  T: now,
  ground: { grounded: true, vy: 0, vel: { length: () => 3 }, ...ground },
  now: { wind: 0.4, rain: 0.2 },
  hero: { phase: 2 },
  keys: new Set(held),
  planets: [{ press: 0.8 }],
  focus: 0,
  sail: { speed },
  opt: { lamp: true },
  heights: () => ({ height: 5, depth: -5, aboveSea: 12 }),
});
const ui = { playing: true, open: undefined, card: null, guide: { isOpen: false } };

describe('what the sound knows of the game', () => {
  it('tells the story until the first planets are there, while the player watches', () => {
    const isStory = (changes) => readScene(gameWith(changes), ui).isStory;

    expect(isStory({ mode: 'cosmic', now: 0 })).toBe(true);
    expect(isStory({ mode: 'orbit', now: 1010 })).toBe(true);
    expect(isStory({ mode: 'orbit', now: 1500 })).toBe(false);
    expect(isStory({ mode: 'ship', now: 1010 })).toBe(false);
  });

  it('reads the body, the weather and the place on the ground', () => {
    expect(readScene(gameWith({ ground: { swim: true, under: true } }), ui)).toMatchObject({
      mode: 'ground',
      isSwimming: true,
      isUnder: true,
      isFlying: false,
      isGrounded: true,
      pace: 3,
      stride: 2,
      wind: 0.4,
      rain: 0.2,
      air: 0.8,
      height: 5,
      aboveSea: 12,
      isPlaying: true,
      isPanelOpen: false,
    });
  });

  it.each([
    [['Space'], 1],
    [['KeyE'], 1],
    [['Space', 'KeyE'], 1],
    [['KeyX'], -1],
    [['KeyE', 'KeyX'], 0],
    [[], 0],
  ])('knows from %j whether the astronaut goes up or down', (held, lift) => {
    expect(readScene(gameWith({ held }), ui).lift).toBe(lift);
  });

  it('reads the engine in the ship, from still to full speed', () => {
    const throttleAt = (speed) => readScene(gameWith({ mode: 'ship', speed }), ui).throttle;

    expect(throttleAt(0)).toBe(0);
    expect(throttleAt(9000)).toBeCloseTo(1);
    expect(throttleAt(-300)).toBe(throttleAt(300));
  });

  it('has all that the cues and the levels ask for', () => {
    const walking = readScene(gameWith(), ui);
    const swimming = readScene(gameWith({ ground: { swim: true } }), ui);

    expect(cuesBetween(walking, swimming)).toEqual(['splashIn']);
    expect(Object.values(loopLevels(walking)).every(Number.isFinite)).toBe(true);
  });
});
