import { describe, expect, it } from 'vitest';
import { ENEMY_TYPES } from '../../../../src/data/enemies/enemy-types.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawTrail } from '../../../../src/render/fighters/trail.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const SWING = [0, 4, 8].map((tipX) => ({ tipX, tipY: 0, innerX: tipX, innerY: 6 }));

function smearOf(fighter, ready = true) {
  const { context, log } = createRecordingContext(null);
  drawTrail(createPainter(context), { fighter: { ...fighter, trail: SWING }, sheet: { ready } });

  return log;
}

describe('the smear of a swing', () => {
  it('follows the weapon of a raider', () => {
    expect(smearOf({ side: 'enemy', def: ENEMY_TYPES.assassin })).not.toEqual([]);
  });

  it('is left to the sheet of a hero, and of a raider whose sheet has the light of his weapon', () => {
    expect(smearOf({ side: 'player' })).toEqual([]);
    for (const id of ['vaulter', 'sawyer', 'thornman']) {
      expect(smearOf({ side: 'enemy', def: ENEMY_TYPES[id] }), id).toEqual([]);
    }
  });
});
