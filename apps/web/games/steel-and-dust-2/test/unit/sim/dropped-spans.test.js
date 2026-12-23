import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { FALLING_PLANKS } from '../../../src/data/lake-hazards.js';
import { LAKE_SPRITES } from '../../../src/data/lake-sprites.js';
import { updateFallingPlanks } from '../../../src/sim/hazards/falling-planks.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { RUN, SPAN, heapGame, heapRoad } from '../../support/heap-road.js';

const { shake, width, fallBonus } = FALLING_PLANKS;
let road;

beforeAll(() => {
  road = heapRoad();
});

afterAll(() => road.leave());

function run(game, ticks) {
  for (let i = 0; i < ticks; i++) {
    game.tickCount++;
    updateFallingPlanks(game);
  }
}

const states = (game) => game.fallingPlanks.map((plank) => plank.state);

function stoodOn(offset, raiders = []) {
  const placed = raiders.map(([kind, at]) => [kind, road.at(at)]);
  const start = heapGame({ x: road.at(offset), raiders: placed });
  run(start.game, 1);

  return start;
}

describe('an old span over a dry pit', () => {
  it('crashes down on the floor of it and lies there', () => {
    const { game, sounds } = stoodOn(SPAN);
    game.player.x = road.at(SPAN - 100);
    run(game, shake + 30);
    const [span] = game.fallingPlanks;

    expect(span.state).toBe('gone');
    expect(span.lies).toBe(groundAt(game.terrain, span.x));
    expect(sounds.filter((key) => key === 'boardsDown')).toHaveLength(1);
    expect(game.particles.some(({ kind }) => kind === 'lump')).toBe(true);
  });

  it('takes the raiders on it down with it, for a bonus', () => {
    const { game, raiders } = stoodOn(SPAN, [['knife', SPAN + 10]]);
    game.player.x = road.at(SPAN - 100);
    const { score } = game;
    run(game, shake);

    expect(raiders[0].state).toBe('juggle');
    expect(raiders[0].hp).toBeLessThan(raiders[0].maxHp);
    expect(game.score).toBeGreaterThan(score + fallBonus);
    expect(game.floaters.some(({ text }) => text === 'Dropped!')).toBe(true);
  });

  it('comes down on whoever stands under it, a raider harder than the hero', () => {
    const { game, raiders } = stoodOn(SPAN, [['knife', SPAN - 12]]);
    const floor = groundAt(game.terrain, road.at(SPAN));
    raiders[0].y = floor;
    Object.assign(game.player, { x: road.at(SPAN + 8), y: floor });
    run(game, shake + 30);

    const lost = ({ hp, maxHp }) => maxHp - hp;
    expect(lost(game.player)).toBeGreaterThan(0);
    expect(lost(raiders[0])).toBeGreaterThan(lost(game.player));
  });

  it('does not strike a hero falling with it', () => {
    const { game } = stoodOn(SPAN);
    Object.assign(game.player, { airborne: true, y: groundAt(game.terrain, game.player.x) - 18 });
    run(game, shake + 30);

    expect(game.player.hp).toBe(game.player.maxHp);
  });
});

describe('a run of old spans', () => {
  const { after } = LAKE_SPRITES.bmOldSpan;

  it('is one bridge of places, end to end', () => {
    const { game } = heapGame({ x: road.at(100) });

    expect(game.fallingPlanks.map(({ place }) => place)).toEqual([0, 0, 1, 2]);
    expect(RUN[1] - RUN[0]).toBe(width);
  });

  it('holds its next place a while longer once the one before it has dropped', () => {
    const { game } = stoodOn(RUN[0]);
    game.player.x = road.at(700);
    run(game, shake + after - 1);
    expect(states(game).slice(1)).toEqual(['gone', 'whole', 'whole']);

    run(game, 2);
    expect(states(game).slice(1)).toEqual(['gone', 'shaking', 'whole']);
  });

  it('goes place by place under a hero who runs it, behind his feet', () => {
    const { game } = heapGame({ x: road.at(RUN[0] - 32) });
    for (let x = RUN[0] - 32; x < RUN[2] + 40; x += 2.6) {
      game.player.x = road.at(x);
      run(game, 1);
      const under = game.fallingPlanks.find((plank) => Math.abs(plank.x - game.player.x) <= 30);
      expect(under?.state ?? 'whole').not.toBe('falling');
    }

    run(game, shake * 2);
    expect(states(game).slice(1)).toEqual(['gone', 'gone', 'gone']);
  });
});
