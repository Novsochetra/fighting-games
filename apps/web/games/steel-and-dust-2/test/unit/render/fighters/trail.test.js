import { describe, expect, it } from 'vitest';
import { ENEMY_TYPES } from '../../../../src/data/enemies/enemy-types.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawTrail } from '../../../../src/render/fighters/trail.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const SWING = [0, 4, 8].map((tipX) => ({ tipX, tipY: 0, innerX: tipX, innerY: 6 }));

function smearOf(fighter, { ready = true, drawnBlows } = {}) {
  const { context, log } = createRecordingContext(null);
  const swinging = { ...fighter, trail: SWING };
  drawTrail(createPainter(context), { fighter: swinging, sheet: { ready }, drawnBlows });

  return log;
}

describe('the smear of a swing', () => {
  it('follows the weapon of a raider', () => {
    expect(smearOf({ side: 'enemy', def: ENEMY_TYPES.assassin })).not.toEqual([]);
  });

  it('is left to the sheet of a hero', () => {
    expect(smearOf({ side: 'player' })).toEqual([]);
  });

  it('is left out on a road whose raiders have theirs drawn in', () => {
    const raider = { side: 'enemy', def: ENEMY_TYPES.assassin };
    expect(smearOf(raider, { drawnBlows: true })).toEqual([]);
  });
});
