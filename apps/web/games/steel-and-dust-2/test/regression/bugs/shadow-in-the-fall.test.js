import { describe, expect, it, vi } from 'vitest';
import { PREAH_KHAN } from '../../../src/data/backdrops/preah-khan.js';
import { createPainter } from '../../../src/render/painter.js';
import { isAloft } from '../../../src/render/ride/framed-floor.js';
import { createRecordingContext } from '../../support/recording-canvas.js';

// Bug: as the heroes fell through the gate's roof the shadow they throw on a floor fell with them, a
// dark bar in the open air under their feet (Preah Khan of Kampong Svay, round 3)
vi.mock('../../../src/render/fighters/hero-fighter.js', () => ({ drawHeroFighter: () => {} }));

const { drawFighter } = await import('../../../src/render/fighters/draw-fighter.js');

const { pkFall } = PREAH_KHAN.rides;
const HERO = { side: 'player', state: 'idle', stateTime: 0, invincible: 0, hitShake: 0 };

function barsUnder(options) {
  const { context, log } = createRecordingContext(null);
  const fighter = { ...HERO, x: 100, y: 90, scale: 1, def: {}, joints: {} };
  const scene = { fighter, sheet: { ready: true }, tickCount: 0, floor: 104 };
  drawFighter(createPainter(context), { ...scene, ...options });

  return log.filter((call) => call.startsWith('fillRect(')).length;
}

describe('a hero who falls with no floor under him', () => {
  it('throws no shadow, and has one wherever there is a floor', () => {
    expect(barsUnder({ aloft: true })).toBe(0);
    expect(barsUnder({ aloft: false })).toBe(1);
    expect(barsUnder({})).toBe(1);
  });

  it('is aloft from the tick the roof is gone', () => {
    expect(isAloft(pkFall, { time: 47, brace: 48 })).toBe(false);
    expect(isAloft(pkFall, { time: 48, brace: 48 })).toBe(true);
  });

  it('keeps his shadow on every ride that does not ask for this', () => {
    expect(isAloft({ breaks: {} }, { time: 60, brace: 48 })).toBe(false);
    expect(isAloft(undefined, { time: 60, brace: 48 })).toBe(false);
  });
});
