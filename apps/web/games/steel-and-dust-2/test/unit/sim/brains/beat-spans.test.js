import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { SPAN_BREAKING } from '../../../../src/data/span-breaking.js';
import { tryBreakingSpan } from '../../../../src/sim/brains/enemy/beat-spans.js';
import { RUN, SPAN, heapGame, heapRoad } from '../../../support/heap-road.js';

const HALF = 32;
let road;

beforeAll(() => {
  road = heapRoad();
});

afterAll(() => road.leave());

function breakers(...offsets) {
  const x = road.at(offsets[0] < 500 ? 100 : 700);
  const { game, raiders } = heapGame({
    x,
    raiders: offsets.map((at) => ['beamsman', road.at(at)]),
  });
  game.fences = [];

  return { game, raiders };
}

const offsetOf = (x) => x - road.at(0);

function toWork(game, raider) {
  for (let i = 0; i < 400 && raider.state !== 'attack'; i++) {
    if (!tryBreakingSpan(game, raider)) {
      return false;
    }

    raider.x += raider.vx;
  }

  return raider.state === 'attack';
}

describe('a Span Breaker with an old span in reach', () => {
  it('stands on the bank at its nearer end, facing it', () => {
    const { game, raiders } = breakers(330);
    const [raider] = raiders;

    expect(toWork(game, raider)).toBe(true);
    expect(raider.move.id).toBe('beatSpan');
    expect(offsetOf(raider.x)).toBeCloseTo(SPAN + HALF + SPAN_BREAKING.back, 0);
    expect(raider.facing).toBe(-1);
  });

  it('leaves the fight to the others meanwhile', () => {
    const { game, raiders } = breakers(330);
    const [raider] = raiders;
    const tokens = game.attackTokens;
    Object.assign(game, { attackTokens: tokens - 1 });
    raider.hasToken = true;
    tryBreakingSpan(game, raider);

    expect(raider.hasToken).toBe(false);
    expect(game.attackTokens).toBe(tokens);
  });

  it('works at the outer end of a run, never standing on the next span', () => {
    const { game, raiders } = breakers(760);
    game.player.x = road.at(RUN[1]);
    toWork(game, raiders[0]);

    expect(offsetOf(raiders[0].x)).toBeCloseTo(RUN[0] - HALF - SPAN_BREAKING.back, 0);
  });

  it('leaves a run whole until a hero is out on it', () => {
    const { game, raiders } = breakers(760);
    const hero = game.player;
    expect(tryBreakingSpan(game, raiders[0])).toBe(false);

    Object.assign(hero, { x: road.at(RUN[2]), y: hero.y + 48 });
    expect(tryBreakingSpan(game, raiders[0])).toBe(false);

    Object.assign(hero, { y: hero.y - 48 - 20, airborne: true });
    expect(tryBreakingSpan(game, raiders[0])).toBe(true);
  });

  it('works alone: a second one fights', () => {
    const { game, raiders } = breakers(330, 350);

    expect(tryBreakingSpan(game, raiders[0])).toBe(true);
    expect(tryBreakingSpan(game, raiders[1])).toBe(false);
  });

  it('stands back and watches it go once he is through', () => {
    const { game, raiders } = breakers(276);
    tryBreakingSpan(game, raiders[0]);
    raiders[0].ai.span.state = 'shaking';
    Object.assign(raiders[0], { state: 'idle', move: null });

    expect(tryBreakingSpan(game, raiders[0])).toBe(true);
    expect(raiders[0].state).toBe('idle');
  });

  it('looks round from it at once when a blow finds him', () => {
    const { game, raiders } = breakers(276);
    const [raider] = raiders;
    tryBreakingSpan(game, raider);
    raider.ai.span.state = 'shaking';
    raider.hp -= 6;

    expect(tryBreakingSpan(game, raider)).toBe(false);
  });
});

describe('a Span Breaker with no span to beat', () => {
  it('fights: none within reach', () => {
    const { game, raiders } = breakers(SPAN + HALF + SPAN_BREAKING.reach + 30);

    expect(tryBreakingSpan(game, raiders[0])).toBe(false);
  });

  it('fights: a fence stands in his way', () => {
    const { game, raiders } = breakers(330);
    game.fences = [{ x: road.at(300), y: raiders[0].y, hits: 0, sides: new Map() }];

    expect(tryBreakingSpan(game, raiders[0])).toBe(false);
  });

  it('is not kept from it by stakes, on a deck over his way or before him, where he hops over it', () => {
    const { game, raiders } = breakers(330);
    const [raider] = raiders;
    const y = raider.y - 48;
    const stakes = { x: road.at(300), y, hits: 1, ownFloor: true, sides: new Map() };
    game.terrain.platforms.push({ x: road.at(280), y, width: 40, kind: 'tile' });
    game.fences = [stakes];
    expect(tryBreakingSpan(game, raider)).toBe(true);

    Object.assign(stakes, { y: raider.y });
    raider.ai.span = null;
    expect(tryBreakingSpan(game, raider)).toBe(true);
  });

  it('fights: he is down in the pit under it', () => {
    const { game, raiders } = breakers(330);
    Object.assign(raiders[0], { x: road.at(SPAN), y: raiders[0].y + 48 });

    expect(tryBreakingSpan(game, raiders[0])).toBe(false);
  });

  it('turns on the hero for a while when a blow finds him, then goes back', () => {
    const { game, raiders } = breakers(330);
    const [raider] = raiders;
    tryBreakingSpan(game, raider);
    raider.hp -= 6;
    expect(tryBreakingSpan(game, raider)).toBe(false);
    expect(raider.ai.span).toBeNull();

    game.tickCount += SPAN_BREAKING.cross;
    expect(tryBreakingSpan(game, raider)).toBe(true);
  });
});
