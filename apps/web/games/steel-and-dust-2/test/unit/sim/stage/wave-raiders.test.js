import { describe, expect, it } from 'vitest';
import { missionEnemyKinds } from '../../../../src/data/missions/mission-enemies.js';
import { delayOf, kindsOf, postsOf } from '../../../../src/sim/stage/wave-raiders.js';
import { PREAH_KHAN, openZone, zoneOf } from '../../../support/preah-khan-route.js';
import { runTicks } from '../../../support/test-game.js';

const on = (difficulty) => ({ settings: { difficulty } });
const wave = {
  kinds: ['knife'],
  standing: [{ kind: 'sling', x: 40 }],
  fromNormal: { kinds: ['grunt'], standing: [{ kind: 'sentry', x: 80 }] },
};

describe('the raiders of a wave', () => {
  it('are more on every difficulty but Easy, where the wave says so', () => {
    const men = [0, 1, 2].map((level) => [
      kindsOf(on(level), wave),
      postsOf(on(level), wave).map(({ kind }) => kind),
    ]);

    expect(men).toEqual([
      [['knife'], ['sling']],
      [
        ['knife', 'grunt'],
        ['sling', 'sentry'],
      ],
      [
        ['knife', 'grunt'],
        ['sling', 'sentry'],
      ],
    ]);
  });

  it('are the same on every difficulty where it says nothing', () => {
    expect(kindsOf(on(2), { kinds: ['knife'] })).toEqual(['knife']);
    expect(postsOf(on(2), { kinds: ['knife'] })).toEqual([]);
  });

  it('come in 28 ticks apart, or as far apart as the wave says', () => {
    const delays = (one) => [0, 1, 2].map((i) => delayOf(one, i));
    expect(delays({})).toEqual([20, 28, 28]);
    expect(delays({ gaps: [20, 100] })).toEqual([20, 100, 28]);
  });

  it('stand at their posts in the galleries, one of them on the roof that gives way', () => {
    const index = zoneOf('gallery');
    const { game, zone } = openZone(index);
    runTicks(game, 1);
    const posted = game.fighters
      .filter((one) => one.posted)
      .map(({ kind, x }) => [kind, x - zone.left]);

    expect(posted).toContainEqual(['hauler', 566]);
    expect(posted).toContainEqual(['sentry', 820]);
    expect(missionEnemyKinds(PREAH_KHAN.index)).toContain('sentry');
  });
});
