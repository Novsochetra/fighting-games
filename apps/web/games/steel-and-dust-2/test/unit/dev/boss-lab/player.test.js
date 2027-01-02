import { describe, expect, it, vi } from 'vitest';
import { createPlayer } from '../../../../dev/boss-lab/src/player.js';
import { TICK_MS } from '../../../../src/config.js';

function playerWith({ frames = Infinity } = {}) {
  const waiting = [];
  const shown = { count: 0 };
  const onStop = vi.fn();
  const next = async (steps) => {
    shown.count += steps;

    return shown.count < frames;
  };
  const win = { requestAnimationFrame: (callback) => waiting.push(callback) };
  const player = createPlayer(win, { next, onStop });

  // half a tick over, so that no rounding of the clock can hide one
  const screen = async (ticks) => waiting.shift()?.((ticks + 0.5) * TICK_MS);

  return { player, shown, onStop, screen };
}

describe('the player of the boss lab', () => {
  it.each([
    [1, 8],
    [0.5, 4],
    [0.25, 2],
  ])('at speed %f shows %i frames in eight ticks', async (speed, count) => {
    const { player, shown, screen } = playerWith();
    player.clock.speed = speed;
    player.start();
    await screen(0);
    await screen(8);
    expect(shown.count).toBe(count);
  });

  it('stops at the end of the scene', async () => {
    const { player, shown, onStop, screen } = playerWith({ frames: 3 });
    player.start();
    await screen(0);
    await screen(3);
    await screen(6);
    expect(onStop).toHaveBeenCalledOnce();
    expect(shown.count).toBe(3);
  });
});
