import { afterEach, describe, expect, it, vi } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { seededRandom } from '../../support/seeded-random.js';
import { approachesOf, reachOf } from '../../support/wave-approach.js';

const SEED = 1313;
const mission = MISSIONS.find(({ theme }) => theme === 'phnomKulen');
const zones = mission.zones.filter(({ boss }) => !boss);
const waves = zones.flatMap((zone) =>
  zone.waves.map((wave, waveIndex) => ({ zone, wave, waveIndex, label: zone.label })),
);
// the stone roofs that are walked on, each with a wave fought by it: [zone, wave, road x from its left wall]
const ROOFS = [
  ['Lychee Trail', 3, 790],
  ['Lychee Trail', 3, 830],
  ['Carved River', 2, 750],
  ['Carved River', 2, 790],
  ['Behind the Falls', 2, 620],
  ['The Great Falls', 2, 560],
  ['The Stone Elephant', 0, -60],
];
const madeUpOf = ({ kinds, standing = [] }) =>
  [...kinds, '|', ...standing.map(({ kind }) => kind)].join(' ');

afterEach(() => vi.restoreAllMocks());

describe("Phnom Kulen's raiders", () => {
  it.each(waves)('come near in wave $waveIndex of the $label, high or low', (place) => {
    for (const ahead of [0, 60]) {
      for (const onTop of [false, true]) {
        vi.spyOn(Math, 'random').mockImplementation(seededRandom(SEED));
        const approaches = approachesOf(mission, { ...place, x: place.wave.at + ahead, onTop });

        const { kinds, standing = [] } = place.wave;
        expect(approaches.length).toBe(kinds.length + standing.length);
        expect(approaches.filter(({ kind, gap }) => gap >= reachOf(kind))).toEqual([]);
      }
    }
  });

  it.each(ROOFS)(
    'leap up to a hero on the stone roof of the %s, wave %i, at %i',
    (label, waveIndex, x) => {
      const zone = zones.find((one) => one.label === label);
      const wave = zone.waves[waveIndex];
      vi.spyOn(Math, 'random').mockImplementation(seededRandom(SEED));
      const place = { zone, wave, waveIndex, x: zone.left + x, onTop: true };
      const approaches = approachesOf(mission, place);
      const posted = (wave.standing ?? []).map(({ kind }) => kind);

      expect(
        approaches.filter(({ kind, gap }) => !posted.includes(kind) && gap >= reachOf(kind)),
      ).toEqual([]);
    },
  );

  it.each(zones)('never come as the same wave twice in the $label', (zone) => {
    const made = zone.waves.map(madeUpOf);

    expect(new Set(made).size).toBe(made.length);
  });

  it.each(zones)('hold some of the high ways of the $label', (zone) => {
    expect(zone.waves.filter(({ standing = [] }) => standing.length).length).toBeGreaterThan(1);
  });
});
