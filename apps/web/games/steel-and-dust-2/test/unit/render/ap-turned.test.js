import { describe, expect, it } from 'vitest';
import { AP_CHINS } from '../../../src/data/ap-chins.js';
import { AP_EYES } from '../../../src/data/ap-eyes.js';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { eyesOf } from '../../../src/render/fighters/ap-turned.js';

const at = (own) => ({ frame: ['idle', 0], x: 200, y: 110, facing: 1, size: 1.5, ...own });

describe('the light in her eyes', () => {
  it('knows every frame of her sheet', () => {
    const { strips } = ENEMY_SPRITES.ap;
    expect(Object.keys(AP_EYES).sort()).toEqual(Object.keys(strips).sort());
    for (const [strip, { frames }] of Object.entries(strips)) {
      expect(AP_EYES[strip], strip).toHaveLength(frames);
    }
  });

  it('knows her chin in every frame too, two numbers for each', () => {
    for (const [strip, { frames }] of Object.entries(ENEMY_SPRITES.ap.strips)) {
      expect(AP_CHINS[strip], strip).toHaveLength(frames * 2);
    }
  });

  it('lies on both irises, the same to either side of her', () => {
    const right = eyesOf(at());
    const left = eyesOf(at({ facing: -1 }));
    expect(right).toHaveLength(2);
    expect(left.map(({ x }) => 200 - x)).toEqual(right.map(({ x }) => x - 200));
    expect(left.map(({ y }) => y)).toEqual(right.map(({ y }) => y));
  });

  it('is one light in profile, and none behind shut lids', () => {
    expect(eyesOf(at({ frame: ['plunge', 0] }))).toHaveLength(1);
    expect(eyesOf(at({ frame: ['lightsOut', 0] }))).toEqual([]);
  });
});
