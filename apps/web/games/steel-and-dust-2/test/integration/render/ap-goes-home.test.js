import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { drawSpriteEnemy } from '../../../src/render/fighters/enemy-fighter.js';
import { createTintCache } from '../../../src/render/fighters/tint.js';
import { drawHalo, drawHeart } from '../../../src/render/fx/ghost-glow.js';
import { createPainter } from '../../../src/render/painter.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { COURT, apCourt } from '../../support/ap-court.js';
import { createRecordingContext } from '../../support/recording-canvas.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

vi.mock('../../../src/render/fx/ghost-glow.js', async (importOriginal) => ({
  ...(await importOriginal()),
  drawHalo: vi.fn(),
  drawHeart: vi.fn(),
}));

const originalRandom = Math.random;
const COMES = 360;
const AT_REST = 60;

let leave = () => {};
beforeEach(() => {
  Math.random = seededRandom(24);
});
afterEach(() => {
  Math.random = originalRandom;
  leave();
});

const sheets = {
  images: { ap: { recordingId: () => 'sheet' } },
  tints: createTintCache(() => createRecordingContext(null).context.canvas),
};

// the bead as the whole of her is drawn on that tick
function beadOn(fighter, tickCount) {
  vi.clearAllMocks();
  const painter = createPainter(createRecordingContext(null).context);
  drawSpriteEnemy(painter, { sheets, fighter, tickCount, shakeX: 0, floor: 184, fx: {} });
  const halo = drawHalo.mock.calls.map(([, one]) => one).find(({ hue }) => hue === 'warm');

  return { halo: halo?.alpha ?? 0, heart: drawHeart.mock.calls[0]?.[1].size ?? 0 };
}

// from the last tick of her way on: how much of the light is still hers, and how much of it the lamp's
function goingHome() {
  const setting = apCourt({ court: { ...COURT, gateLamp: [330, 60] } });
  const { game } = setting;
  ({ leave } = setting);
  runTicks(game, COMES);

  const her = game.boss;
  knockOut(game, her, 1);
  for (let i = 0; i < 600 && her.yielding.phase !== 'rest'; i++) {
    runTicks(game, 1);
  }

  const lamp = game.lamps.find(({ place }) => place === 'gate');

  return Array.from({ length: AT_REST }, (_, i) => {
    const drawn = { ...beadOn(her, i), lit: lamp.lit };
    runTicks(game, 1);

    return drawn;
  });
}

describe('the light of the Ap as it comes to the lamp over the gate', () => {
  it('goes into the flame as that takes light: never less of the two together than one whole', () => {
    const seen = goingHome();

    expect(seen[0].halo).toBeGreaterThan(0.9);
    expect(seen[0].heart).toBeGreaterThan(0);
    for (const { halo, lit } of seen) {
      expect(halo + lit).toBeGreaterThanOrEqual(0.99);
    }
  });

  it('is all in the lamp soon, and nothing of the bead is left before it', () => {
    const seen = goingHome();
    const last = seen.findIndex(({ halo, heart }) => halo === 0 && heart === 0);

    expect(last).toBeGreaterThan(6);
    expect(last).toBeLessThan(24);
    expect(seen[last].lit).toBe(1);
  });
});
