import { readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import { PRISM_HUNTER_KIT } from '../../src/data/enemies/boss-kits/prism-hunter.js';
import { ENEMY_MOVES } from '../../src/data/enemies/enemy-moves.js';

const samplesOf = (name) =>
  JSON.parse(readFileSync(new URL(`./fixtures/scenario-${name}.json`, import.meta.url), 'utf8'))
    .samples;

// Bug: the bot stood for good under a slinger it could not climb to, and `-u` records such a run as gladly.
// Once one of these fails, look for another seed.
describe('the recorded runs of Phnom Kulen', () => {
  it('fight through the river, and through the cave up to the falls', () => {
    const wavesIn = (name, zone) =>
      new Set(
        samplesOf(name)
          .filter((sample) => sample.zone === zone)
          .map(({ wave }) => wave),
      );

    expect([...wavesIn('phnomKulen', 1)]).toEqual([-1, 0, 1, 2]);
    expect([...wavesIn('phnomKulenFalls', 2)]).toEqual([0, 1, 2]);
    expect(wavesIn('phnomKulenFalls', 3)).toContain(1);
  });

  it('wake the Prism Hunter, see every skill of his, and see him fall', () => {
    const { greeting, rises, rest, close, skills, ultimate, phaseTwo } = PRISM_HUNTER_KIT;
    const known = [
      ...[greeting, rises, rest, ultimate.move, phaseTwo.opener],
      ...[...close.moves, ...skills.map(({ move }) => move)],
    ];
    const samples = samplesOf('prismHunter');
    const his = samples.flatMap(({ enemies }) =>
      enemies.filter(({ kind }) => kind === 'prismHunter'),
    );
    const shown = new Set(his.map(({ move }) => move));

    expect([...shown]).toEqual(expect.arrayContaining(known.map((id) => ENEMY_MOVES[id].name)));
    expect(samples.at(-1).boss).toBe(0);
  });
});
