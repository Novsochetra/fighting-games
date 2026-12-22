import { describe, expect, it, vi } from 'vitest';
import { createMusic } from '../../../src/audio/music.js';
import { TUNES } from '../../../src/data/tunes.js';

function player() {
  const synth = { context: { currentTime: 0 }, tone: vi.fn(), burst: vi.fn() };
  const music = createMusic(synth);
  const delays = () =>
    [...synth.tone.mock.calls, ...synth.burst.mock.calls].map(([{ delay }]) => delay);

  return { music, synth, delays };
}

function listen({ music, synth }, seconds) {
  for (let step = 0; step < seconds * 60; step++) {
    synth.context.currentTime += 1 / 60;
    music.update();
  }
}

describe('the music', () => {
  it.each(Object.keys(TUNES))('plays %s round and round without a stop', (name) => {
    const band = player();
    band.music.play(name);
    listen(band, (30 / TUNES[name].tempo) * TUNES[name].bars * 8);
    const once = band.synth.tone.mock.calls.length;
    listen(band, (30 / TUNES[name].tempo) * TUNES[name].bars * 8);

    expect(once).toBeGreaterThan(0);
    expect(band.synth.tone.mock.calls.length).toBeGreaterThanOrEqual(once * 2 - 8);
  });

  it('does not play what it missed all at once after the page was away', () => {
    const band = player();
    band.music.play('menu');
    listen(band, 1);
    band.synth.tone.mockClear();

    band.synth.context.currentTime += 600;
    band.music.update();

    expect(band.synth.tone.mock.calls.length).toBeLessThan(12);
  });

  it('never asks for a note in the past', () => {
    const band = player();
    band.music.play('menu');
    listen(band, 3);

    expect(Math.min(...band.delays())).toBeGreaterThanOrEqual(0);
  });

  it('is quiet until a tune is chosen', () => {
    const band = player();
    listen(band, 1);

    expect(band.delays()).toEqual([]);
  });
});
