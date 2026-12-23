import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { AP_HEIGHT } from '../../../src/data/ap.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { screenEdges } from '../../../src/sim/fighters/arena-bounds.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { COURT, SANCTUARY, apCourt } from '../../support/ap-court.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks, tap } from '../../support/test-game.js';

const COMES = 360;
const RIGHT = 0;
const FOOT = Math.PI / 2;
const LEFT = Math.PI;
// how far the slow bob of her flight carries her
const BOB = 3;
const COURTS = [
  ['the court of these tests', COURT],
  ['her own', SANCTUARY],
];

const originalRandom = Math.random;
let leave = () => {};
beforeEach(() => {
  Math.random = seededRandom(7);
});
afterEach(() => {
  Math.random = originalRandom;
  leave();
});

function amongLights(court) {
  const setting = apCourt({ at: 192, court: { ...court, fences: [], pillars: [] } });
  ({ leave } = setting);
  const { game } = setting;
  runTicks(game, COMES);
  startMove(game, game.boss, 'falseLights');
  runTicks(game, 80);

  return { ...setting, boss: game.boss, hero: game.player };
}

// the hero at `at` off the court's left wall, the ring round him turned so that the true light of it is at `turn`
function seat({ game, left, boss, hero }, { at, turn }) {
  const x = left + at;
  Object.assign(hero, { x, y: groundAt(game.terrain, x), vx: 0, vy: 0, state: 'idle', hp: 100 });
  boss.ai.ring.x = x;
  runTicks(game, 30);
  Object.assign(boss.ai.ring, { x, turn });
  runTicks(game, 1);
}

const heightOf = ({ game, boss }) => groundAt(game.terrain, boss.x) - boss.y;

function strike({ game, boss, hero }) {
  Object.assign(hero, { x: boss.x - 14, y: boss.y + 24, facing: 1, airborne: true });
  startMove(game, hero, 'AL');
  for (let i = 0; i < 12 && boss.move.id === 'falseLights'; i++) {
    Object.assign(hero, { y: boss.y + 24, vy: 0 });
    runTicks(game, 1);
  }
}

describe.each(COURTS)('the true light on %s', (_name, court) => {
  it('never sinks into the stone, wherever the hero stands', () => {
    const setting = amongLights(court);
    for (let at = 24; at <= 360; at += 24) {
      for (let turn = 0; turn < Math.PI * 2; turn += Math.PI / 8) {
        setting.boss.moveTime = 80;
        seat(setting, { at, turn });
        expect(heightOf(setting), `hero at ${at}, turned ${turn}`).toBeGreaterThanOrEqual(
          AP_HEIGHT.caught - 0.01,
        );
      }
    }
  });

  // struck out of it over the raised sides of the court she hung there with her face under the floor
  it.each([
    ['the left shoulder', { at: 88, turn: LEFT }],
    ['the right shoulder', { at: 296, turn: RIGHT }],
    ['the foot of the ring', { at: 192, turn: FOOT }],
    ['the foot of it on the left shoulder', { at: 44, turn: FOOT }],
    ['the foot of it on the right shoulder', { at: 340, turn: FOOT }],
  ])('leaves her whole over %s from the tick it is struck', (_place, spot) => {
    const setting = amongLights(court);
    seat(setting, spot);
    strike(setting);
    expect(setting.boss.move.id).toBe('apFound');

    for (let tick = 0; tick < 60; tick++) {
      expect(heightOf(setting), `tick ${tick}`).toBeGreaterThan(AP_HEIGHT.caught - BOB);
      runTicks(setting.game, 1);
    }
  });

  // the ring reaches to the edge of the picture, and half of her hung outside it while she could be struck
  it.each([
    ['right', { at: 300, turn: RIGHT }],
    ['left', { at: 84, turn: LEFT }],
  ])('brings her in from the %s edge of the picture', (_side, spot) => {
    const setting = amongLights(court);
    const { game, boss } = setting;
    seat(setting, spot);
    strike(setting);
    runTicks(game, 60);
    expect(boss.move.id).toBe('apFound');

    const { left, right } = screenEdges(game);
    expect(Math.min(boss.x - left, right - boss.x)).toBeGreaterThan(38);
  });

  it('can be struck from the ground as it goes by at the foot of the ring', () => {
    const setting = amongLights(court);
    const { game, left, boss, hero } = setting;
    seat(setting, { at: 192, turn: FOOT });
    Object.assign(hero, { x: boss.x - 18, y: groundAt(game.terrain, left + 192), facing: 1 });
    tap(game, 'light');
    runTicks(game, 12);
    expect(boss.move.id).toBe('apFound');
  });
});
