import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { besideHero, raidersOf, standing, step } from '../../support/river-crew.js';
import { seededRandom } from '../../support/seeded-random.js';

const originalRandom = Math.random;
// on the causeway's long level stretch
const HERO = 640;
const TICKS = 900;

beforeEach(() => {
  Math.random = seededRandom(2712);
});

afterEach(() => {
  Math.random = originalRandom;
});

function watched(places) {
  const scene = standing('causeway', HERO);
  const { game } = scene;
  const men = besideHero(scene, HERO, places).map((raider) => ({
    raider,
    blows: 0,
    still: 0,
    longest: 0,
    x: raider.x,
    trail: 0,
  }));
  let most = 0;

  step(game, TICKS, () => {
    most = Math.max(most, raidersOf(game).filter(({ state }) => state === 'attack').length);
    men.forEach(noteTick);
  });

  return { men, most };
}

function noteTick(man) {
  const { raider } = man;
  const strikes = raider.state === 'attack';
  man.blows += strikes && !man.struck ? 1 : 0;
  man.struck = strikes;
  man.trail = Math.max(man.trail, raider.trail.length);

  const stands = ['idle', 'walk'].includes(raider.state) && Math.abs(raider.x - man.x) < 5;
  man.still = stands ? man.still + 1 : 0;
  man.x = stands ? man.x : raider.x;
  man.longest = Math.max(man.longest, man.still);
}

describe('a crew about a hero who stands still', () => {
  const CREW = [
    ['oarsman', 70],
    ['diver', 96],
    ['bomber', 130],
    ['poler', -80],
  ];

  it('has a turn for everyone, never more than two at once, and nobody stands about', () => {
    const { men, most } = watched(CREW);

    expect(Math.min(...men.map(({ blows }) => blows))).toBeGreaterThan(0);
    expect(most).toBeLessThanOrEqual(2);
    expect(Math.max(...men.map(({ longest }) => longest))).toBeLessThan(200);
  });

  it('leaves no pale line behind what it swings and throws', () => {
    const { men } = watched(CREW);

    expect(men.map(({ trail }) => trail)).toEqual([0, 0, 0, 0]);
  });
});
