import { readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import { KRUT_KIT } from '../../src/data/enemies/boss-kits/krut.js';
import { ENEMY_MOVES } from '../../src/data/enemies/enemy-moves.js';
import { MISSIONS } from '../../src/data/missions/index.js';
import { PREAH_KHAN_SCENARIO } from '../support/preah-khan-scenario.js';

const recorded = (name) =>
  JSON.parse(readFileSync(new URL(`./fixtures/scenario-${name}.json`, import.meta.url), 'utf8'));
const { zones } = MISSIONS[PREAH_KHAN_SCENARIO.mission];

// Bug: with other raiders on the road the bot stood before the stakes of its first zone for good, and never beat
// Krut. `-u` records such a run as gladly: once one of these fails, look for another seed.
describe('the recorded runs of Preah Khan', () => {
  it('go through every zone of the road, and meet Krut', () => {
    const halves = ['preahKhan', 'preahKhanTemple'].map((name) => recorded(name).samples);
    const [road, temple] = halves.map((samples) => [...new Set(samples.map(({ zone }) => zone))]);

    // each half begins in a zone the bot is put into, so the temple's is the one the road's walks up to
    expect(road.at(-1)).toBe(temple[0]);
    expect([...road, ...temple.slice(1)]).toEqual(zones.map((_, index) => index));
    expect(halves[1].at(-1).boss).toBeGreaterThan(0);
  });

  it('show every skill of Krut, and the clear card once he is calm', () => {
    const { greeting, close, skills, ultimate, phaseTwo } = KRUT_KIT;
    const known = [
      ...[greeting, ...close.moves, ultimate.move, phaseTwo.opener],
      ...skills.map(({ move }) => move),
    ];
    const { samples } = recorded('krut');
    const his = samples.flatMap(({ enemies }) => enemies.filter(({ kind }) => kind === 'krut'));
    const shown = new Set(his.map(({ move }) => move));

    expect([...shown]).toEqual(expect.arrayContaining(known.map((id) => ENEMY_MOVES[id].name)));
    expect(samples.at(-1)).toMatchObject({ mode: 'clear', boss: 0 });
  });
});
