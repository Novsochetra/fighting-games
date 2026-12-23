import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { cutOf, saw } from '../../../src/sim/hazards/sawn-spans.js';
import { SPAN, heapGame, heapRoad } from '../../support/heap-road.js';

const MOVE = ENEMY_MOVES.sawPost;
let road;

beforeAll(() => {
  road = heapRoad();
});

afterAll(() => road.leave());

function atWork() {
  const start = { x: road.at(100), raiders: [['sawyer', road.at(SPAN + 44)]] };
  const { game, sounds, raiders } = heapGame(start);
  const [sawyer] = raiders;
  const [span] = game.fallingPlanks;
  Object.assign(sawyer, { facing: -1 });
  sawyer.ai.span = span;
  startMove(game, sawyer, 'sawPost');
  sounds.length = 0;

  return { game, sounds, sawyer, span };
}

const play = ({ game, sawyer }, from, to) => {
  for (let time = from; time < to; time++) {
    saw(game, sawyer, MOVE, time);
  }
};

describe('a span being sawn through', () => {
  it('knows how far the cut is, on the boards ahead of his knee', () => {
    const { game, sawyer, span } = atWork();
    sawyer.moveTime = MOVE.startup + MOVE.active / 2;

    expect(cutOf(game, span).share).toBeCloseTo(0.5);
    expect(cutOf(game, span).x).toBeLessThan(span.x + 32);
    expect(cutOf(game, game.fallingPlanks[1])).toBeNull();
  });

  it('is begun over once a blow has stopped him', () => {
    const { game, sawyer, span } = atWork();
    sawyer.moveTime = 100;
    Object.assign(sawyer, { state: 'hurt', move: null });

    expect(cutOf(game, span)).toBeNull();
  });

  it('rasps and throws dust at every stroke, and holds to the last tick', () => {
    const work = atWork();
    play(work, MOVE.startup, MOVE.startup + MOVE.active - 1);

    expect(work.sounds.filter((key) => key === 'sawRasp')).toHaveLength(8);
    expect(work.game.particles.some(({ kind }) => kind === 'grit')).toBe(true);
    expect(work.span.state).toBe('whole');
  });

  it('shakes as he is through it, as if the hero had stood on it', () => {
    const work = atWork();
    play(work, MOVE.startup, MOVE.startup + MOVE.active);

    expect(work.span).toMatchObject({ state: 'shaking', time: 0 });
    expect(work.sounds.at(-1)).toBe('creak');
  });

  it('is let be as soon as his blade no longer meets its boards', () => {
    const work = atWork();
    const { sawyer, span } = work;
    sawyer.x += 2;
    play(work, MOVE.startup, MOVE.startup + 1);
    expect(sawyer.move).toBe(MOVE);
    expect(cutOf(work.game, span).x).toBeLessThan(span.x + 32);

    sawyer.x += 2;
    play(work, MOVE.startup + 1, MOVE.startup + 2);
    expect(sawyer.move).toBeNull();
    expect(span.state).toBe('whole');
  });

  it('is left alone once it goes by itself', () => {
    const work = atWork();
    work.span.state = 'falling';
    play(work, MOVE.startup, MOVE.startup + 1);

    expect(work.sawyer.move).toBeNull();
    expect(work.sounds).toEqual([]);
  });
});
