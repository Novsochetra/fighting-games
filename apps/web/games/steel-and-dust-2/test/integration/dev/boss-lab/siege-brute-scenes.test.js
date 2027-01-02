import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { boxesOf } from '../../../../dev/boss-lab/src/fight/boxes.js';
import { openScene } from '../../../../dev/boss-lab/src/fight/play-scene.js';
import { SIEGE_BRUTE_LAB } from '../../../../dev/boss-lab/src/scenes/siege-brute/index.js';
import { heroesOf } from '../../../../src/sim/coop/heroes.js';
import { seededRandom } from '../../../support/seeded-random.js';

const originalRandom = Math.random;
const scenes = SIEGE_BRUTE_LAB.groups.flatMap((group) => group.scenes);
const played = scenes.filter(({ strip }) => !strip);
const named = (id) => scenes.find((scene) => scene.id === id);

function playThrough(scene) {
  const fight = openScene(SIEGE_BRUTE_LAB, scene);
  const { game, step } = fight;
  const least = heroesOf(game).map(({ hp }) => hp);
  const kinds = new Set();
  for (let i = 0; i < scene.ticks; i++) {
    step();
    heroesOf(game).forEach(({ hp }, who) => (least[who] = Math.min(least[who], hp)));
    boxesOf(game, SIEGE_BRUTE_LAB.blowsOf).forEach(({ kind }) => kinds.add(kind));
  }

  return { ...fight, least, kinds };
}

describe("the Siege Brute's scenes in the boss lab", () => {
  beforeEach(() => {
    Math.random = seededRandom(5);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('have an id of their own each', () => {
    expect(new Set(scenes.map(({ id }) => id)).size).toBe(scenes.length);
  });

  it.each(played.map(({ id }) => id))('%s plays to its end', (id) => {
    const { game } = playThrough(named(id));
    expect(game.boss.kind).toBe('siegeBrute');
  });

  it.each([
    ...['hammer-jump', 'hammer-behind', 'hammer-angry', 'gun-jump', 'gun-close', 'gun-pot'],
    ...['gun-angry', 'charge-jump', 'charge-stairs', 'bombs-between', 'crush-run'],
  ])('%s shows a hero who is not hit', (id) => {
    expect(playThrough(named(id)).least).toEqual([100]);
  });

  it.each([
    ...['hammer-hits', 'hammer-far', 'hammer-pit', 'hammer-stairs', 'hammer-wall', 'hammer-right'],
    ...['gun-hits', 'gun-pit', 'gun-stairs', 'gun-right', 'gun-far', 'charge-hits', 'charge-right'],
    ...['charge-pit', 'charge-pot', 'charge-inside', 'bombs-hit', 'bombs-left', 'bombs-right'],
    ...['bombs-close', 'bombs-five', 'bombs-air', 'crush-hits', 'crush-under', 'crush-step'],
  ])('%s shows a hero who is hit', (id) => {
    expect(playThrough(named(id)).least[0]).toBeLessThan(100);
  });

  it('shows both heroes hit by one charge', () => {
    playThrough(named('charge-two')).least.forEach((hp) => expect(hp).toBeLessThan(100));
  });

  it('shows where his blows count', () => {
    for (const id of ['hammer-hits', 'charge-hits', 'bombs-hit', 'crush-hits']) {
      expect(playThrough(named(id)).kinds, id).toContain('blow');
    }

    expect(playThrough(named('hot')).kinds).toContain('open');
  });

  it('shows him beaten, and the hero', () => {
    const ends = played.filter(({ id }) => id === 'end' || id.startsWith('end-'));
    expect(ends).toHaveLength(8);
    ends.forEach((scene) => expect(playThrough(scene).game.boss.state, scene.id).toBe('ko'));
    expect(playThrough(named('hero-falls')).least[0]).toBeLessThanOrEqual(0);
  });
});
