import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { hurtBox } from '../../../src/sim/combat/boxes.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createPlayingGame, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const KULEN = 13;
const DIVES = ['ledgeDive', 'ledgeDive2', 'ledgeDive3'];

function tigerArena({ gap = 150, hp } = {}) {
  const game = createPlayingGame();
  game.missionIndex = KULEN;
  game.arena = { left: 0, right: 384 };
  game.player.x = 120;
  spawnEnemy(game, 'khla', 1);
  const tiger = game.boss;
  Object.assign(tiger, { entering: false, x: game.player.x + gap, facing: -1 });
  tiger.hp = hp ?? tiger.maxHp;
  tiger.ai.cooldown = 9999;

  return { game, tiger };
}

// plays its move out with nothing else to think about, noting each state the hero passes through
function playOut(game, tiger, ticks) {
  const states = new Set();
  for (let i = 0; i < ticks; i++) {
    runTicks(game, 1);
    tiger.ai.cooldown = 9999;
    states.add(game.player.state);
  }

  return states;
}

const markOf = (game) => game.projectiles.find((shot) => shot.kind === 'pounceMark');
const landsNow = (tiger) =>
  DIVES.includes(tiger.move?.id) && tiger.moveTime === tiger.move.startup + 1;

// plays the ultimate out while the hero runs from side to side, noting each spot marked, where each
// dive lands and how long the tiger is out of reach above the screen
function watchLedgeAmbush(game, tiger) {
  const watched = { marks: [], landings: [], hidden: 0 };
  for (let i = 0; i < 700 && tiger.move; i++) {
    const before = markOf(game);
    playOut(game, tiger, 1);
    const mark = markOf(game);
    if (mark && mark !== before) {
      watched.marks.push(mark.x);
    }

    watched.hidden += hurtBox(tiger) === null && tiger.y < 0 ? 1 : 0;
    if (landsNow(tiger)) {
      watched.landings.push({ x: tiger.x, airborne: tiger.airborne });
    }

    if (i % 60 === 0) {
      game.player.x = i % 120 ? 300 : 80;
    }
  }

  return watched;
}

describe('the Kulen Tiger in a fight', () => {
  beforeEach(() => {
    Math.random = seededRandom(14);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('pounces onto the spot marked under the hero and knocks a hero who stayed off their feet', () => {
    const { game, tiger } = tigerArena();
    startMove(game, tiger, 'tigerPounce');
    playOut(game, tiger, 43);
    expect(markOf(game).x).toBe(120);
    expect(tiger.airborne).toBe(true);
    const states = new Set();
    while (tiger.airborne) {
      playOut(game, tiger, 1).forEach((state) => states.add(state));
    }

    expect(Math.abs(tiger.x - 120)).toBeLessThan(4);
    playOut(game, tiger, 20).forEach((state) => states.add(state));
    expect(states.has('juggle')).toBe(true);
  });

  it('holds a hero standing near it stunned with its roar, but not one in the air', () => {
    const standing = tigerArena({ gap: 90 });
    startMove(standing.game, standing.tiger, 'tigerRoar');
    playOut(standing.game, standing.tiger, 31);
    expect(standing.game.player.state).toBe('hurt');
    expect(standing.game.player.stateTime).toBeGreaterThan(60);

    const jumping = tigerArena({ gap: 90 });
    startMove(jumping.game, jumping.tiger, 'tigerRoar');
    playOut(jumping.game, jumping.tiger, 26);
    Object.assign(jumping.game.player, { airborne: true, vy: -4, state: 'air', y: 150 });
    playOut(jumping.game, jumping.tiger, 5);
    expect(jumping.game.player.state).not.toBe('hurt');
  });

  it('leaves a hero out of its reach alone as it roars', () => {
    const { game, tiger } = tigerArena({ gap: 220 });
    startMove(game, tiger, 'tigerRoar');
    playOut(game, tiger, 31);
    expect(game.player.state).not.toBe('hurt');
  });

  it('springs out of sight onto a ledge and drops on the hero three times, each spot marked', () => {
    const { game, tiger } = tigerArena();
    game.player.invincible = 99999;
    startMove(game, tiger, 'ledgeLeap');
    const { marks, landings, hidden } = watchLedgeAmbush(game, tiger);
    expect(marks).toHaveLength(3);
    expect(hidden).toBeGreaterThan(90);
    expect(landings.map((landing) => landing.airborne)).toEqual([false, false, false]);
    landings.forEach((landing, i) => expect(Math.abs(landing.x - marks[i])).toBeLessThan(4));
  });

  it('is out of sight above the screen while it waits on the ledge', () => {
    const { game, tiger } = tigerArena();
    startMove(game, tiger, 'ledgeLeap');
    playOut(game, tiger, 110);
    expect(hurtBox(tiger)).toBeNull();
    // its feet over the screen's top edge: none of it is drawn
    expect(tiger.y).toBeLessThan(0);
  });

  // the hero cannot fall and now and then backs off across the arena, as a player keeping away would
  it('fights a whole bout with every move of its kit', () => {
    const { game, tiger } = tigerArena({ hp: 100 });
    tiger.ai.cooldown = 0;
    const used = new Set();
    for (let i = 0; i < 6000; i++) {
      if (i % 600 === 0) {
        game.player.x = tiger.x > 192 ? 20 : 364;
      }

      if (i % 900 === 0) {
        game.fighters = game.fighters.filter(
          (fighter) => fighter.side === 'player' || fighter.def.boss,
        );
      }

      runTicks(game, 1);
      game.player.hp = game.player.maxHp;
      tiger.hp = Math.max(tiger.hp, 40);
      used.add(tiger.move?.id);
    }

    expect([...used]).toEqual(
      expect.arrayContaining([
        'clawSwipe',
        'pawSlam',
        'tigerPounce',
        'tigerRoar',
        'ledgeLeap',
        'ledgeDive3',
      ]),
    );
  });
});
