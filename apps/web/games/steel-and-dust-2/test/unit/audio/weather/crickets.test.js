import { describe, expect, it } from 'vitest';
import { chirpNow } from '../../../../src/audio/live/weather/crickets.js';
import { weatherAt } from '../../../../src/audio/live/weather/levels.js';
import { VIEW_WIDTH } from '../../../../src/config.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';

const index = MISSIONS.findIndex(({ theme }) => theme === 'banteayChhmar');
const { zones } = MISSIONS[index];
const zoneOf = (scene) => zones.findIndex((zone) => zone.scene === scene);

const heardIn = (scene, offset) => {
  const zoneIndex = zoneOf(scene);
  const x = zones[zoneIndex].left + offset;

  return weatherAt({
    mode: 'play',
    missionIndex: index,
    camera: { x: x - VIEW_WIDTH / 2 },
    stage: { zoneIndex },
  }).crickets;
};

describe("Banteay Chhmar's crickets", () => {
  it('are not heard by day, begin as the light goes and are loudest in the fallen heart', () => {
    expect(heardIn('baray', 400)).toBe(0);
    expect(heardIn('gallery', 400)).toBe(0);
    expect(heardIn('gallery', 1400)).toBeGreaterThan(0);
    expect(heardIn('yard', 600)).toBeGreaterThan(heardIn('gallery', 1400));
    expect(heardIn('heart', 600)).toBe(1);
    expect(heardIn('sanctuary', 200)).toBe(0);
  });

  it('chirp one at a time, sooner where they are louder, and not at all where there are none', () => {
    const weather = { nextChirp: 0 };

    expect(chirpNow(weather, { level: 0, now: 5 })).toBe(false);
    expect(chirpNow(weather, { level: 1, now: 5 })).toBe(true);
    expect(chirpNow(weather, { level: 1, now: 5.1 })).toBe(false);
    expect(weather.nextChirp).toBeGreaterThanOrEqual(5.45);
  });
});
