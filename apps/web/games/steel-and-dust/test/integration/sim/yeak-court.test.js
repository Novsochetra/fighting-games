import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { hurtBox } from '../../../src/sim/combat/boxes.js';
import { resetRun } from '../../../src/sim/reset-run.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createPlayingGame, runTicks } from '../../support/test-game.js';
import { COURT } from '../../support/yeak-game.js';

const originalRandom = Math.random;
const mission = MISSIONS[COURT];
const zone = mission.zones.at(-1);

// the hero come up to the court's left edge, everything on the road before it behind him
function atTheCourt() {
  const heard = [];
  const game = createPlayingGame({ io: { sfx: (key) => heard.push(key) } });
  resetRun(game, COURT);
  game.mode = 'play';
  game.stage.zoneIndex = mission.zones.length - 1;
  game.player.x = zone.left + 20;
  game.player.y = groundAt(game.terrain, game.player.x);
  game.player.invincible = 99999;
  game.camera.x = zone.left;
  game.crates = [];
  runTicks(game, 4);

  return { game, boss: game.boss, heard };
}

function untilUp(game, boss) {
  let ticks = 0;
  while (boss.surfacing > 0 && ticks < 400) {
    runTicks(game, 1);
    ticks++;
  }

  return ticks;
}

// his bounds hold him as a tick starts, so a blow's shove may leave him a part of a pixel out until
// the next one
const SHOVE = 1;

describe("the Tower's Court", () => {
  beforeEach(() => {
    Math.random = seededRandom(2122);
  });

  afterEach(() => {
    Math.random = originalRandom;
  });

  it('meets the hero with the Yeak rising out of the flood, out of reach until he is up', () => {
    const { game, boss, heard } = atTheCourt();

    expect(boss.kind).toBe('yeak');
    expect(hurtBox(boss)).toBeNull();
    const ticks = untilUp(game, boss);
    expect(ticks).toBeGreaterThan(90);
    expect(heard).toContain('splash');
    runTicks(game, 2);
    expect(boss.move.id).toBe('guardianRoar');
    expect(hurtBox(boss)).not.toBeNull();
  });

  it('holds him to the causeway for a whole fight, at one height', () => {
    const { game, boss } = atTheCourt();
    const { y } = boss;
    untilUp(game, boss);
    for (let i = 0; i < 1500; i++) {
      game.player.invincible = 99999;
      game.player.x = zone.left + 60 + ((i * 0.7) % 170);
      runTicks(game, 1);
      expect(boss.y).toBe(y);
      expect(boss.x).toBeGreaterThanOrEqual(zone.bossBounds[0] - SHOVE);
      expect(boss.x).toBeLessThanOrEqual(zone.bossBounds[1] + SHOVE);
    }
  });

  it('ends with his bow and the climb to his pedestal, and he is stone before the road is over', () => {
    const { game, boss, heard } = atTheCourt();
    untilUp(game, boss);
    knockOut(game, boss, 1);
    const seen = [];
    for (let i = 0; i < 900 && !game.clearTime; i++) {
      runTicks(game, 1);
      if (seen.at(-1) !== boss.yielding.phase) {
        seen.push(boss.yielding.phase);
      }
    }

    expect(seen).toEqual(['bow', 'wade', 'climb', 'stone', 'rest']);
    expect(game.fighters).toContain(boss);
    expect(boss.airborne).toBe(false);
    expect(heard).not.toContain('voiceBossKo');
    expect(game.banner.text).not.toContain('down');
  });
});

describe('the water he goes down into', () => {
  const FLOOR = 152;

  // the flood's row on every tick he is on his way under, and once he is stone
  function waterAsHeSinks(hp) {
    const { game, boss } = atTheCourt();
    untilUp(game, boss);
    boss.hp = hp(boss.maxHp);
    knockOut(game, boss, 1);
    const flood = game.terrain.floods.at(-1);
    const rows = [];
    for (let i = 0; i < 600 && boss.yielding.phase !== 'rest'; i++) {
      runTicks(game, 1);
      if (boss.yielding.sunk > 0 && boss.yielding.phase === 'wade') {
        rows.push(flood.level);
      }
    }

    return { game, rows, flood };
  }

  it('stands over the causeway till he is under, however soon he was beaten', () => {
    const { rows } = waterAsHeSinks(() => 0);

    expect(rows.length).toBeGreaterThan(30);
    expect(Math.max(...rows)).toBeLessThan(FLOOR);
  });

  it('washes a hero off the drowned landing to the shore unhurt, as the fight is won', () => {
    const { game, boss } = atTheCourt();
    untilUp(game, boss);
    Object.assign(game.player, { x: zone.left + 76, y: 168, hp: game.player.maxHp });
    boss.hp = 0;
    knockOut(game, boss, 1);
    runTicks(game, 260);

    expect(game.player.y).toBeLessThanOrEqual(FLOOR);
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it('runs off behind him, so the causeway is dry as the road ends', () => {
    const { game, flood } = waterAsHeSinks(() => 0);
    for (let i = 0; i < 600 && !game.clearTime; i++) {
      runTicks(game, 1);
    }

    expect(flood.level).toBeGreaterThan(FLOOR + 24);
  });
});

describe('a Yeak beaten on a road with no pedestal of his', () => {
  it('goes back under the flood', () => {
    const { game, boss } = atTheCourt();
    untilUp(game, boss);
    game.stage.zoneIndex = 0;
    knockOut(game, boss, 1);
    runTicks(game, 420);

    expect(game.fighters).not.toContain(boss);
  });
});
