import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { beatSpan, splitOf } from '../../../src/sim/hazards/beaten-spans.js';
import { SPAN, heapGame, heapRoad } from '../../support/heap-road.js';

const MOVE = ENEMY_MOVES.beatSpan;
let road;

beforeAll(() => {
  road = heapRoad();
});

afterAll(() => road.leave());

function atWork() {
  const start = { x: road.at(100), raiders: [['beamsman', road.at(SPAN + 44)]] };
  const { game, sounds, raiders } = heapGame(start);
  const [breaker] = raiders;
  const [span] = game.fallingPlanks;
  Object.assign(breaker, { facing: -1 });
  breaker.ai.span = span;
  startMove(game, breaker, 'beatSpan');
  sounds.length = 0;

  return { game, sounds, breaker, span };
}

const play = ({ game, breaker }, from, to) => {
  for (let time = from; time < to; time++) {
    beatSpan(game, breaker, MOVE, time);
  }
};

describe('a span being beaten down', () => {
  it('knows how far it is split, on the boards ahead of him', () => {
    const { game, breaker, span } = atWork();
    breaker.moveTime = MOVE.startup + MOVE.active / 2;

    expect(splitOf(game, span).share).toBeCloseTo(0.5);
    expect(splitOf(game, span).x).toBeLessThan(span.x + 32);
    expect(splitOf(game, game.fallingPlanks[1])).toBeNull();
  });

  it('is begun over once a blow has stopped him', () => {
    const { game, breaker, span } = atWork();
    breaker.moveTime = 100;
    Object.assign(breaker, { state: 'hurt', move: null });

    expect(splitOf(game, span)).toBeNull();
  });

  it('thuds and throws splinters at every stroke, and holds to the last tick', () => {
    const work = atWork();
    play(work, MOVE.startup, MOVE.startup + MOVE.active - 1);

    expect(work.sounds.filter((key) => key === 'blunt')).toHaveLength(6);
    expect(work.game.particles.some(({ kind }) => kind === 'grit')).toBe(true);
    expect(work.span.state).toBe('whole');
  });

  it('shakes as he is through it, as if the hero had stood on it', () => {
    const work = atWork();
    play(work, MOVE.startup, MOVE.startup + MOVE.active);

    expect(work.span).toMatchObject({ state: 'shaking', time: 0 });
    expect(work.sounds.at(-1)).toBe('creak');
  });

  it('is let be as soon as he is shoved off his post', () => {
    const work = atWork();
    const { breaker, span } = work;
    breaker.x += 2;
    play(work, MOVE.startup, MOVE.startup + 1);
    expect(breaker.move).toBe(MOVE);
    expect(splitOf(work.game, span).x).toBeLessThan(span.x + 32);

    breaker.x += 2;
    play(work, MOVE.startup + 1, MOVE.startup + 2);
    expect(breaker.move).toBeNull();
    expect(span.state).toBe('whole');
  });

  it('is left alone once it goes by itself', () => {
    const work = atWork();
    work.span.state = 'falling';
    play(work, MOVE.startup, MOVE.startup + 1);

    expect(work.breaker.move).toBeNull();
    expect(work.sounds).toEqual([]);
  });
});
