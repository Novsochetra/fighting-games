import { describe, expect, it } from 'vitest';
import { drawBossBar } from '../../../src/render/hud/boss-bar.js';
import { hiddenShare } from '../../../src/sim/bosses/false-naga-swim.js';
import { recordingPainter } from './fx/fx-recorder.js';

const boss = (pool) => ({
  def: { name: 'FALSE NAGA' },
  state: 'idle',
  hp: 50,
  maxHp: 100,
  hpLag: 60,
  pool,
});

function drawn(pool) {
  const { painter } = recordingPainter();
  const alphas = [];
  const { alpha } = painter;
  painter.alpha = (value) => {
    alphas.push(value);

    return alpha.call(painter, value);
  };
  drawBossBar(painter, boss(pool));

  return alphas;
}

describe("a boss's name plate", () => {
  it('is seen through while the False Naga is under the water, and is whole over any other', () => {
    expect(Math.max(...drawn(null))).toBe(1);

    const deep = drawn({ sunk: 200 });
    expect(hiddenShare(boss({ sunk: 200 }))).toBe(1);
    expect(Math.max(...deep.slice(0, -1))).toBeLessThan(0.5);
  });

  it('leaves the painter as it found it', () => {
    const deep = drawn({ sunk: 200 });

    expect(deep[deep.length - 1]).toBe(1);
  });
});
