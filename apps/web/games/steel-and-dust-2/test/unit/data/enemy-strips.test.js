import { describe, expect, it } from 'vitest';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';

const twins = new Set(Object.values(ENEMY_TYPES).flatMap((type) => type.twin ?? []));
const bossTypes = Object.entries(ENEMY_TYPES).filter(
  ([kind, type]) => type.boss && !twins.has(kind),
);

// the last of them show him getting up, but for one who has a strip of his own for it; one who only
// kneels has no frames of lying down
function leastDownFrames(type, sprite) {
  if (type.kneels) {
    return 5;
  }

  return sprite.strips.getup ? 7 : 9;
}

describe('the strips of the enemy sheets', () => {
  it('draw every enemy type with the strips it needs', () => {
    const onFeet = ({ inPools, hangs, apart }) => !inPools && !hangs && !apart;
    for (const type of Object.values(ENEMY_TYPES).filter(onFeet)) {
      const sprite = ENEMY_SPRITES[type.sprite];
      expect(sprite, type.name).toBeDefined();
      for (const strip of ['idle', 'walk', 'attack', 'hurt', 'ko']) {
        expect(sprite.strips[strip], `${type.name} ${strip}`).toBeDefined();
      }

      expect(sprite.strips.ko.frames, type.name).toBeGreaterThanOrEqual(
        leastDownFrames(type, sprite),
      );
    }
  });

  it('draw one made of parts, a face and two hands, with a strip for each and one for his end', () => {
    for (const type of Object.values(ENEMY_TYPES).filter(({ apart }) => apart)) {
      expect(Object.keys(ENEMY_SPRITES[type.sprite].strips), type.name).toEqual(
        expect.arrayContaining(['idle', 'hurt', 'ko']),
      );
    }
  });

  it('draw one that never leaves its pools, never walks and never falls with strips of its own', () => {
    for (const type of Object.values(ENEMY_TYPES).filter(({ inPools }) => inPools)) {
      expect(Object.keys(ENEMY_SPRITES[type.sprite].strips), type.name).toEqual(
        expect.arrayContaining(['idle', 'hurt', 'rise', 'rest', 'end']),
      );
    }
  });

  it('give every boss who stands on the ground a slam and a charge strip', () => {
    // the lions have moves of their own only, and rush at no one, the Ap is a ghost afloat and the False Naga never leaves its pools
    for (const [, type] of bossTypes.filter(
      ([, { reach, floats, inPools }]) => reach && !floats && !inPools,
    )) {
      expect(ENEMY_SPRITES[type.sprite].strips.slam, type.name).toBeDefined();
      expect(ENEMY_SPRITES[type.sprite].strips.charge, type.name).toBeDefined();
    }
  });
});
