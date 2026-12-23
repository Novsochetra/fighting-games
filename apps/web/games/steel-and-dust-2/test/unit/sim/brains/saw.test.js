import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { SAWING } from '../../../../src/data/sawing.js';
import { trySawing } from '../../../../src/sim/brains/enemy/saw.js';
import { RUN, SPAN, heapGame, heapRoad } from '../../../support/heap-road.js';

const HALF = 32;
let road;

beforeAll(() => {
  road = heapRoad();
});

afterAll(() => road.leave());

function sawyers(...offsets) {
  const x = road.at(offsets[0] < 500 ? 100 : 700);
  const { game, raiders } = heapGame({ x, raiders: offsets.map((at) => ['sawyer', road.at(at)]) });
  game.fences = [];

  return { game, raiders };
}

const offsetOf = (x) => x - road.at(0);

function toWork(game, raider) {
  for (let i = 0; i < 400 && raider.state !== 'attack'; i++) {
    if (!trySawing(game, raider)) {
      return false;
    }

    raider.x += raider.vx;
  }

  return raider.state === 'attack';
}

describe('a Sawyer with an old span in reach', () => {
  it('kneels on the bank at its nearer end, facing it', () => {
    const { game, raiders } = sawyers(330);
    const [raider] = raiders;

    expect(toWork(game, raider)).toBe(true);
    expect(raider.move.id).toBe('sawPost');
    expect(offsetOf(raider.x)).toBeCloseTo(SPAN + HALF + SAWING.kneel, 0);
    expect(raider.facing).toBe(-1);
  });

  it('leaves the fight to the others meanwhile', () => {
    const { game, raiders } = sawyers(330);
    const [raider] = raiders;
    const tokens = game.attackTokens;
    Object.assign(game, { attackTokens: tokens - 1 });
    raider.hasToken = true;
    trySawing(game, raider);

    expect(raider.hasToken).toBe(false);
    expect(game.attackTokens).toBe(tokens);
  });

  it('works at the outer end of a run, never kneeling on the next span', () => {
    const { game, raiders } = sawyers(760);
    game.player.x = road.at(RUN[1]);
    toWork(game, raiders[0]);

    expect(offsetOf(raiders[0].x)).toBeCloseTo(RUN[0] - HALF - SAWING.kneel, 0);
  });

  it('leaves a run whole until a hero is out on it', () => {
    const { game, raiders } = sawyers(760);
    const hero = game.player;
    expect(trySawing(game, raiders[0])).toBe(false);

    Object.assign(hero, { x: road.at(RUN[2]), y: hero.y + 48 });
    expect(trySawing(game, raiders[0])).toBe(false);

    Object.assign(hero, { y: hero.y - 48 - 20, airborne: true });
    expect(trySawing(game, raiders[0])).toBe(true);
  });

  it('works alone: a second one fights', () => {
    const { game, raiders } = sawyers(330, 350);

    expect(trySawing(game, raiders[0])).toBe(true);
    expect(trySawing(game, raiders[1])).toBe(false);
  });

  it('stands back and watches it go once he is through', () => {
    const { game, raiders } = sawyers(276);
    trySawing(game, raiders[0]);
    raiders[0].ai.span.state = 'shaking';
    Object.assign(raiders[0], { state: 'idle', move: null });

    expect(trySawing(game, raiders[0])).toBe(true);
    expect(raiders[0].state).toBe('idle');
  });

  it('looks round from it at once when a blow finds him', () => {
    const { game, raiders } = sawyers(276);
    const [raider] = raiders;
    trySawing(game, raider);
    raider.ai.span.state = 'shaking';
    raider.hp -= 6;

    expect(trySawing(game, raider)).toBe(false);
  });
});

describe('a Sawyer with no span to cut', () => {
  it('fights: none within reach', () => {
    const { game, raiders } = sawyers(SPAN + HALF + SAWING.reach + 30);

    expect(trySawing(game, raiders[0])).toBe(false);
  });

  it('fights: a fence stands in his way', () => {
    const { game, raiders } = sawyers(330);
    game.fences = [{ x: road.at(300), y: raiders[0].y, hits: 0, sides: new Map() }];

    expect(trySawing(game, raiders[0])).toBe(false);
  });

  it('is not kept from it by a hurdle, on a deck over his way or before him, where he hops over it', () => {
    const { game, raiders } = sawyers(330);
    const [raider] = raiders;
    const y = raider.y - 48;
    const hurdle = { x: road.at(300), y, hits: 1, hurdle: true, sides: new Map() };
    game.terrain.platforms.push({ x: road.at(280), y, width: 40, kind: 'tile' });
    game.fences = [hurdle];
    expect(trySawing(game, raider)).toBe(true);

    Object.assign(hurdle, { y: raider.y });
    raider.ai.span = null;
    expect(trySawing(game, raider)).toBe(true);
  });

  it('fights: he is down in the pit under it', () => {
    const { game, raiders } = sawyers(330);
    Object.assign(raiders[0], { x: road.at(SPAN), y: raiders[0].y + 48 });

    expect(trySawing(game, raiders[0])).toBe(false);
  });

  it('turns on the hero for a while when a blow finds him, then goes back', () => {
    const { game, raiders } = sawyers(330);
    const [raider] = raiders;
    trySawing(game, raider);
    raider.hp -= 6;
    expect(trySawing(game, raider)).toBe(false);
    expect(raider.ai.span).toBeNull();

    game.tickCount += SAWING.cross;
    expect(trySawing(game, raider)).toBe(true);
  });
});
