import { describe, expect, it } from 'vitest';
import { CALL_NAMES, bakeCall } from '../../../../src/audio/live/weather/call-paints.js';
import { callsNow, createCalls } from '../../../../src/audio/live/weather/calls.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { createFakeAudioContext } from '../fake-audio-context.js';

const every = { creak: 10 };
const quiet = { fighters: [] };
const fight = { fighters: [{ side: 'enemy', state: 'idle' }] };

function heardOver(seconds, game) {
  const weather = { calls: { ...createCalls(), buffers: { creak: {} } } };
  const ticks = Array.from({ length: seconds * 10 }, (_, i) => i / 10);

  return ticks.flatMap((now) => callsNow(weather, { game, every, now })).length;
}

describe('what calls along the road', () => {
  it('calls about as often as the zone says', () => {
    const heard = heardOver(1000, quiet);

    expect(heard).toBeGreaterThan(70);
    expect(heard).toBeLessThan(140);
  });

  it('is hushed while there is a fight', () => {
    expect(heardOver(200, fight)).toBe(0);
  });

  it.each(CALL_NAMES)('%s can be made', (name) => {
    const samples = bakeCall(createFakeAudioContext(), name).getChannelData(0);

    expect(samples.some((value) => Math.abs(value) > 0.9)).toBe(true);
    expect(samples.every(Number.isFinite)).toBe(true);
  });

  it('is known wherever a road names it', () => {
    const named = MISSIONS.flatMap(({ zones }) =>
      zones.flatMap(({ ambience }) => Object.keys(ambience?.calls ?? {})),
    );

    expect(new Set(named).size).toBe(CALL_NAMES.length);
    expect(CALL_NAMES).toEqual(expect.arrayContaining(named));
  });
});
