import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { FENCE } from '../../../src/data/lake-hazards.js';
import { createFences, updateFences } from '../../../src/sim/hazards/fences.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { heapGame, heapRoad } from '../../support/heap-road.js';

const AT = 340;
const DECK_UP = 48;
let road;

beforeAll(() => {
  road = heapRoad();
});

afterAll(() => road.leave());

function besideOne({
  hurdleUp = 0,
  heroUp = 0,
  hurdle = true,
  ownFloor = false,
  deck = [AT - 60, 120],
}) {
  const { game } = heapGame({ x: road.at(AT - 20) });
  const hero = game.player;
  const floor = hero.y;
  const [from, width] = deck;
  game.terrain.platforms.push({ x: road.at(from), y: floor - DECK_UP, width, kind: 'tile' });
  const [fence] = createFences([{ x: road.at(AT), y: floor - hurdleUp, ownFloor }]);
  game.fences = [{ ...fence, hurdle }];
  hero.y = floor - heroUp;
  updateFences(game);

  return { game, hero, floor };
}

function walksThrough({ game, hero }) {
  hero.x = road.at(AT + 4);
  updateFences(game);

  return hero.x === road.at(AT + 4);
}

const held = FENCE.halfWidth;

describe('a hurdle under a deck, or on one', () => {
  it('holds whoever stands on its own floor', () => {
    for (const up of [0, DECK_UP]) {
      const beside = besideOne({ hurdleUp: up, heroUp: up });
      expect(walksThrough(beside)).toBe(false);
      expect(beside.hero.x).toBe(road.at(AT - held));
    }
  });

  it('is not in the way of a hero on the floor under it, or on the deck over it', () => {
    expect(walksThrough(besideOne({ hurdleUp: DECK_UP }))).toBe(true);
    expect(walksThrough(besideOne({ heroUp: DECK_UP }))).toBe(true);
  });

  it('holds one who jumps at it from its own floor, however high', () => {
    const { game, hero, floor } = besideOne({ hurdleUp: DECK_UP, heroUp: DECK_UP });
    Object.assign(hero, { x: road.at(AT + 4), y: floor - DECK_UP - 50, airborne: true });
    updateFences(game);

    expect(hero.x).toBe(road.at(AT - held));
  });

  it('lets a hero walk off the end of a deck that stops just short of it', () => {
    const beside = besideOne({ heroUp: DECK_UP, deck: [AT - 60, 55] });

    expect(walksThrough(beside)).toBe(true);
  });

  it('is not what the fences of a road are: those shut it at every height', () => {
    expect(walksThrough(besideOne({ heroUp: DECK_UP, hurdle: false }))).toBe(false);
  });

  it('is as open over it as a fence of a road with a way over it (`ownFloor`)', () => {
    const written = { hurdle: false, ownFloor: true };

    expect(walksThrough(besideOne({ ...written, heroUp: DECK_UP }))).toBe(true);
    expect(walksThrough(besideOne(written))).toBe(false);
  });

  it('holds no raider: they know the way through their own stakes', () => {
    const { game, hero } = besideOne({});
    const raider = spawnRaiderAt(game, 'knife', { x: road.at(AT - 14), y: hero.y });
    updateFences(game);

    expect(walksThrough({ game, hero: raider })).toBe(true);
  });
});
