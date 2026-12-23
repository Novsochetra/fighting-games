import { describe, expect, it } from 'vitest';
import { FX_COLORS } from '../../../../src/art/fx-colors.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawParticles } from '../../../../src/render/fx/particles.js';
import { RUBBLE_MOVERS, throwLump } from '../../../../src/sim/fx/rubble.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const FLOOR = 180;
const terrain = { heights: new Int16Array(400).fill(FLOOR), platforms: [], water: [] };

function thrown() {
  const game = { particles: [], fxSeed: 7 };
  throwLump(game, { x: 200, y: 120, vx: 1.2, vy: -2, debris: 'seaSpout' });

  return game.particles[0];
}

describe('a lump of rubble', () => {
  it('flies, bounces once and lies where it came down', () => {
    const lump = thrown();
    const lows = [];
    for (let i = 0; i < 200; i++) {
      RUBBLE_MOVERS.lump(lump, terrain);
      lows.push(lump.y);
    }

    expect(lump).toMatchObject({ bounced: true, resting: true, y: FLOOR });
    expect(Math.max(...lows)).toBe(FLOOR);
    expect(lump.x).toBeGreaterThan(200);
  });

  it('is drawn in the three tones its stuff is named for, lit along its top', () => {
    const { context, log } = createRecordingContext(null);
    drawParticles(createPainter(context), [thrown()]);

    for (const tone of FX_COLORS.seaSpout) {
      expect(log).toContain(`fillStyle=${tone}`);
    }
  });
});
