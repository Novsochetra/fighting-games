import { describe, expect, it, vi } from 'vitest';
import { createRehearsal } from '../../../src/view/rehearsal.js';

const allSteps = (rehearsal) => {
  for (let i = 0; i < 50; i++) {
    rehearsal.step();
  }
};

describe('the unseen rehearsal of the story', () => {
  it('waits for the shaders, then draws one moment a step, each once', async () => {
    const draw = vi.fn();
    const rehearsal = createRehearsal({ compile: async () => {}, draw });
    const ready = rehearsal.prepare();
    rehearsal.step();
    expect(draw).not.toHaveBeenCalled();

    await ready;
    rehearsal.step();
    expect(draw).toHaveBeenCalledTimes(1);

    allSteps(rehearsal);
    const times = draw.mock.calls.map(([time]) => time);
    expect(new Set(times).size).toBe(times.length);
  });

  it('forgets a universe that another has replaced', async () => {
    const waiting = [];
    const draw = vi.fn();
    const compile = () => new Promise((resolve) => waiting.push(resolve));
    const rehearsal = createRehearsal({ compile, draw });
    const first = rehearsal.prepare();
    rehearsal.prepare();

    waiting[0]();
    await first;
    allSteps(rehearsal);

    expect(draw).not.toHaveBeenCalled();
  });
});
