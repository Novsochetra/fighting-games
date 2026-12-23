import { describe, expect, it } from 'vitest';
import { drawApOnStone } from '../../../src/render/fighters/ap-on-stone.js';
import { OVER_COURT } from '../../../src/render/fighters/ap-veil.js';
import { createPainter } from '../../../src/render/painter.js';
import { createRecordingContext } from '../../support/recording-canvas.js';

const ap = (own) => ({
  def: { floats: true },
  ai: { greeted: true },
  state: 'walk',
  animTime: 0,
  x: 200,
  y: 110,
  ...own,
});

function record(fighters) {
  const { context, log } = createRecordingContext(null);
  drawApOnStone(createPainter(context), { game: { fighters, stage: { zoneIndex: 0 } } });

  return log;
}

describe('the light of the Ap on the stones near her', () => {
  it('brightens them by their own tones while she is lit', () => {
    expect(record([ap()])).toContain('globalCompositeOperation=color-dodge');
  });

  it('still finds what is right by her while it gutters', () => {
    const caught = { move: { beats: 'caught' }, moveTime: 1, state: 'attack' };

    expect(record([ap(caught)])).toContain('globalCompositeOperation=color-dodge');
  });

  it('lies behind the stones for the greater part, so their lines are not lost in it', () => {
    const lit = record([ap()]);
    const veil = lit.indexOf('globalCompositeOperation=lighter');

    expect(OVER_COURT).toBeLessThan(0.5);
    expect(veil).toBeGreaterThan(-1);
    expect(veil).toBeLessThan(lit.indexOf('globalCompositeOperation=color-dodge'));
  });

  it('is gone with her own, and is nobody else’s', () => {
    const beaten = ap({ yielding: { phase: 'rest', time: 0 } });
    const raider = { def: {}, x: 100, y: 184 };

    expect(record([beaten, raider])).toEqual([]);
  });
});
