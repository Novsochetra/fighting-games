import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { PRISM_HUNTER_MOVES } from '../../../src/data/enemies/moves/prism-hunter-moves.js';
import { END } from '../../../src/data/enemies/prism-hunter-beats.js';
import { PRISM_HUNTER_FX_SPRITES } from '../../../src/data/prism-hunter-fx-sprites.js';
import { moveLength } from '../../../src/data/moves/define-move.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import {
  FLOOR,
  LEDGE_UP,
  at,
  duelWithPrismHunter,
  heal,
  meetPrismHunter,
} from '../../support/prism-hunter-duel.js';
import { drawsPrismHunter } from '../../support/prism-hunter-view.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const BEFORE_HE_STANDS = ['hunterSleeps', 'hunterRises'];

function playAndDraw(game, ticks) {
  const { draw, drawn, misses, counts } = drawsPrismHunter();
  for (let i = 0; i < ticks; i++) {
    runTicks(game, 1);
    heal(game);
    draw(game);
  }

  return { misses: [...new Set(misses)], draws: counts.draws, drawn: drawn() };
}

function playToTheEnd() {
  const game = duelWithPrismHunter();
  game.boss.hp = 0;
  knockOut(game, game.boss, 1);

  return playAndDraw(game, END.rest + 20);
}

const onALedge = ({ player }) =>
  Object.assign(player, { x: at(60), y: FLOOR - LEDGE_UP, airborne: false, vy: 0 });

const inMove = (name, before = () => {}) => {
  const game = BEFORE_HE_STANDS.includes(name) ? meetPrismHunter() : duelWithPrismHunter();
  before(game);
  startMove(game, game.boss, name);

  return playAndDraw(game, moveLength(PRISM_HUNTER_MOVES[name]) + 40);
};

describe('the Prism Hunter as he is drawn', () => {
  beforeEach(() => {
    Math.random = seededRandom(5);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it.each(Object.keys(PRISM_HUNTER_MOVES))('keeps to the pixel grid through %s', (name) => {
    const { misses, draws } = inMove(name);
    expect(misses).toEqual([]);
    expect(draws).toBeGreaterThan(0);
  });

  it('keeps to it to the end, as his mirrors and his plates fall', () => {
    const { misses, drawn } = playToTheEnd();
    expect(misses).toEqual([]);
    expect(drawn).toContain('hunterPlates');
  });

  it('wears every effect painted for him', () => {
    const moves = Object.keys(PRISM_HUNTER_MOVES).map((name) => inMove(name));
    // where his shot ends, on the floor or off the picture, depends on where the hero stands
    const shots = [60, 120, 180, 240].map((x) =>
      inMove('hunterShot', ({ player }) => Object.assign(player, { x: at(x) })),
    );
    const last = [inMove('hunterThrust', onALedge), playToTheEnd()];
    const all = new Set([...moves, ...shots, ...last].flatMap(({ drawn }) => drawn));
    Object.keys(PRISM_HUNTER_FX_SPRITES).forEach((name) => expect(all, name).toContain(name));
  });
});
