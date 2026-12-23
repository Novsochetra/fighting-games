import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { FENCE } from '../../../src/data/lake-hazards.js';
import { HURDLE } from '../../../src/data/thorn-fences.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { isBroken, strikeFence, updateFences } from '../../../src/sim/hazards/fences.js';
import { missionOf } from '../../../src/sim/stage/mission.js';
import { BREACH, FENCE_AT, SPAN, heapGame, heapRoad, play } from '../../support/heap-road.js';

let road;

beforeAll(() => {
  road = heapRoad();
});

afterAll(() => road.leave());

const CLEAR = 340;

function fallen(...offsets) {
  const { game, sounds, raiders } = heapGame({
    x: road.at(CLEAR - 60),
    raiders: offsets.map((at) => ['thornman', road.at(at)]),
  });
  raiders.forEach((raider) => knockOut(game, raider, 1));

  return { game, sounds, raiders, hurdles: game.fences.filter(({ hurdle }) => hurdle) };
}

describe('the hurdle of a Thorn Bearer who falls', () => {
  it('stays standing before him with two blows left in it', () => {
    const { game, sounds, hurdles, raiders } = fallen(CLEAR);
    const [hurdle] = hurdles;
    expect(hurdle.x).toBe(raiders[0].x - HURDLE.ahead);
    expect(sounds).toContain('hurdleDown');

    strikeFence(game, hurdle);
    for (let i = 0; i < FENCE.cooldown; i++) {
      updateFences(game);
    }

    expect(isBroken(hurdle)).toBe(false);
    strikeFence(game, hurdle);
    expect(isBroken(hurdle)).toBe(true);
  });

  it('stands twice on a screen, never three times', () => {
    const { hurdles, game } = fallen(300, 340, 390);

    expect(hurdles).toHaveLength(2);
    expect(game.particles.some(({ kind }) => kind === 'lump')).toBe(true);
  });

  it('is not left by a fence, on a span, nor in a breach', () => {
    for (const at of [FENCE_AT + 20, SPAN, (BREACH[0] + BREACH[1]) / 2]) {
      expect(fallen(at).hurdles, `at ${at}`).toHaveLength(0);
    }
  });

  it('is not left in a doorway or on a lift', () => {
    const { game } = heapGame({ x: road.at(CLEAR) });
    const { wayOut, zones } = missionOf(game);
    const at = road.at(CLEAR);
    const whole = { ...wayOut };
    Object.assign(wayOut, { doorway: { left: at - 10, right: at + 10 } });
    expect(fallen(CLEAR).hurdles).toHaveLength(0);
    Object.assign(wayOut, whole);

    zones[0].exit = { x: at - 40, width: 60 };
    expect(fallen(CLEAR).hurdles).toHaveLength(0);
    delete zones[0].exit;
    expect(fallen(CLEAR).hurdles).toHaveLength(1);
  });

  it('is not left at the edge of a drop, where it would shove whoever comes over off it again', () => {
    expect(fallen(BREACH[1] + HURDLE.ahead + 6).hurdles).toHaveLength(0);
    expect(fallen(BREACH[1] + HURDLE.ahead + 10).hurdles).toHaveLength(1);
  });

  it('is no other raider’s', () => {
    const { game, raiders } = heapGame({
      x: road.at(CLEAR - 60),
      raiders: [['shield', road.at(CLEAR)]],
    });
    knockOut(game, raiders[0], 1);

    expect(game.fences).toHaveLength(1);
  });
});

function beaten({ hero, gap }) {
  const { game, raiders } = heapGame({
    x: road.at(hero),
    raiders: [['thornman', road.at(hero + gap)]],
  });
  knockOut(game, raiders[0], 1);

  return { game, bearer: raiders[0], hurdle: game.fences.find((fence) => fence.hurdle) };
}

describe('a hurdle and the hero who won it', () => {
  it('stands against him, never on him', () => {
    const { game, hurdle } = beaten({ hero: CLEAR, gap: 16 });
    expect(hurdle.x).toBe(road.at(CLEAR) + FENCE.halfWidth + 1);

    updateFences(game);
    expect(game.player.x).toBe(road.at(CLEAR));
  });

  it('bursts where he and its bearer leave no room for it', () => {
    expect(beaten({ hero: CLEAR, gap: 6 }).hurdle).toBeUndefined();
  });

  it('pays no heed to a hero on the deck over it', () => {
    const { game, raiders } = heapGame({
      x: road.at(CLEAR),
      raiders: [['thornman', road.at(CLEAR + 16)]],
    });
    const y = game.player.y - 48;
    game.terrain.platforms.push({ x: road.at(CLEAR - 60), y, width: 120, kind: 'tile' });
    Object.assign(game.player, { y });
    knockOut(game, raiders[0], 1);

    expect(game.fences.at(-1).x).toBe(raiders[0].x - HURDLE.ahead);
  });

  it('never throws him into the water for beating a bearer by a breach', () => {
    for (let from = 1; from <= 10; from++) {
      for (let gap = 14; gap <= 26; gap += 2) {
        const { game } = beaten({ hero: BREACH[1] + from, gap });
        let lowest = 0;
        play(game, 60, () => {
          lowest = Math.max(lowest, game.player.y);
        });

        expect(lowest, `${from} from the breach, ${gap} from him`).toBe(152);
      }
    }
  });
});
