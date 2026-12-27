import { describe, expect, it } from 'vitest';
import { layWords, wordsShown } from '../../../../src/render/hud/laid-words.js';

const word = (text, more) => ({ text, x: 190, y: 120, time: 0, big: true, ...more });
const number = (text, more) => ({ text, x: 190, y: 120, time: 0, ...more });

const lay = (floaters, scene) => layWords(floaters, { taken: [], men: [], cameraX: 0, ...scene });

// each through all of its life, as the game shows it
function lives(floaters, scene) {
  return Array.from({ length: 30 }, (_, time) => {
    floaters.forEach((floater) => Object.assign(floater, { time }));

    return lay(floaters, scene).map(({ box }) => box);
  });
}

const overlap = ([one, other]) =>
  one.left < other.left + other.width &&
  other.left < one.left + one.width &&
  one.top < other.top + other.height &&
  other.top < one.top + one.height;

describe('words and numbers that come up on one spot', () => {
  it.each([
    ['a score and the word it is for', word('guard break!'), word('+300')],
    ['the scores of two knocked off a cart at once', word('+300'), word('-300', { x: 204 })],
    ['two blows on one raider', number('12'), number('14', { x: 193, y: 121 })],
    ['a great number and a score', number('48', { size: 2 }), word('+300', { y: 122 })],
    ['two words under the panels', word('ring out!', { y: 10 }), word('+300', { y: 12 })],
    ['two words at the edge', word('guard break!', { x: 2 }), word('+300', { x: 9 })],
  ])('never lie on each other: %s', (_, one, other) => {
    const frames = lives([one, other]);

    expect(frames.every((boxes) => boxes.length === 2)).toBe(true);
    expect(frames.some(overlap)).toBe(false);
  });

  it('take no other place where nothing is in the way', () => {
    const [[one], [, other]] = [lay([number('12')]), lay([number('12'), number('14', { x: 250 })])];

    expect(other.box.top).toBe(one.box.top);
  });

  it('stay where they stand when the other is gone', () => {
    const [first, second] = [word('guard break!'), word('+300')];
    const [, taken] = lives([first, second]).at(-1);

    expect(lay([second])[0].box).toEqual(taken);
  });

  it('make room again where the edge of the screen drives them together', () => {
    const pair = [word('guard break!'), word('+300', { x: 230 })];
    lives(pair);

    expect(overlap(lay(pair, { cameraX: 225 }).map(({ box }) => box))).toBe(false);
  });
});

describe('a word over the fight', () => {
  it('keeps off the plates of the HUD', () => {
    const plate = { left: 160, top: 100, width: 80, height: 30 };

    for (const [box] of lives([word('+300')], { taken: [plate] })) {
      expect(overlap([box, plate])).toBe(false);
    }
  });

  it('keeps off a hero who stands there as it comes, and lets him jump through it later', () => {
    const hero = { left: 183, top: 90, width: 14, height: 40 };
    const heal = word('+10 HP');
    const [[first]] = lives([heal], { men: [hero] });
    const beside = { ...hero, left: first.left, top: first.top };

    expect(overlap([first, hero])).toBe(false);
    expect(lay([heal], { men: [beside] })[0].box.top).toBe(first.top);
  });

  it('waits where there is no room for it', () => {
    const everywhere = { left: 0, top: 0, width: 384, height: 216 };

    expect(lay([word('+300')], { taken: [everywhere] })).toEqual([]);
  });

  it('tells at the edge of the picture what befalls one near it, and nothing of one far off', () => {
    expect(lay([word('+300', { x: -20 })])).toHaveLength(1);
    expect(lay([word('+300', { x: -90 })])).toEqual([]);
  });

  it('is written once if it is said twice on one spot, and never over a plate of its own', () => {
    const call = { text: 'Gale', x: 100, y: 60, lasts: 90 };
    const said = word('Guard break', { x: 100 });
    const again = { ...said, x: 108 };
    const numbers = [number('12'), number('12')];

    expect(wordsShown([call, said, again, ...numbers])).toEqual([again, ...numbers]);
  });
});
