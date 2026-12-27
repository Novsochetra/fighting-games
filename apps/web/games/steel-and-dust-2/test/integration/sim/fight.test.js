import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { ULT_MAX } from '../../../src/config.js';
import { LOOT_TIME } from '../../../src/data/loot.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { heroMoves } from '../../../src/data/styles/index.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { movesetOf, setWeapon } from '../../../src/sim/fighters/loadout.js';
import {
  continueAs,
  continueRun,
  enterNextMission,
  playFromStart,
  restartRun,
  selectMission,
  startPlay,
} from '../../../src/sim/stage/flow.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { CLEAR_TICKS } from '../../../src/sim/stage/stage-clear.js';
import { BREAKS_TICKS } from '../../support/false-naga-game.js';
import { seededRandom } from '../../support/seeded-random.js';
import { placeCrate } from '../../support/terrain-game.js';
import { createPlayingGame, press, release, runTicks, tap } from '../../support/test-game.js';

const originalRandom = Math.random;
// the loot time at its longest, then the clear, with the boss's fall in slow motion before them
const TO_NEXT_MISSION = LOOT_TIME.limit + CLEAR_TICKS + 60;
// Krut walks home and is stone before his loot falls
const TO_HIS_NICHE = 300;
const enemies = (game) => game.fighters.filter((fighter) => fighter.side === 'enemy');

function walkInto(game, x) {
  press(game, 'right');
  for (let i = 0; i < 600 && game.player.x < x; i++) {
    runTicks(game, 1);
  }

  release(game, 'right');
}

// the crate is set on the road before the first zone, so reaching it starts no fight
function sweepFirstCrateOpen(game) {
  placeCrate(game, game.crates[0], 180);
  game.player.x = game.crates[0].x - 15;
  press(game, 'down');
  tap(game, 'light');
  release(game, 'down');
  runTicks(game, 10);
  expect(game.crates[0].broken).toBe(true);
  game.player.x = game.crates[0].x;
  runTicks(game, 40);
}

// the hero goes down and stays down until the defeat menu comes up
function fall(game) {
  Object.assign(game.player, { hp: 0, state: 'ko', stateTime: 80, airborne: false });
  runTicks(game, 1);
}

function standNextTo(game, enemy) {
  game.player.x = enemy.x - 14;
  game.player.facing = 1;
}

describe('a fight, with every system running', () => {
  beforeEach(() => {
    Math.random = seededRandom(7);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('locks the arena and sends in the first wave when the hero enters zone 1', () => {
    const game = createPlayingGame();
    const zone = MISSIONS[0].zones[0];
    walkInto(game, zone.at + 10);
    expect(game.arena).toEqual({ left: zone.left, right: zone.right });
    runTicks(game, 120);
    expect(enemies(game).map((enemy) => enemy.kind)).toEqual(['grunt', 'grunt', 'grunt']);
  });

  it('lands a jab string: the combo counts, the score climbs and the raider reels', () => {
    const game = createPlayingGame();
    spawnEnemy(game, 'grunt', 1);
    const raider = enemies(game)[0];
    raider.entering = false;
    raider.x = 200;
    raider.ai.cooldown = 999;
    standNextTo(game, raider);
    for (let i = 0; i < 3; i++) {
      tap(game, 'light');
      runTicks(game, 8);
    }

    expect(game.combo.count).toBeGreaterThanOrEqual(2);
    expect(game.score).toBeGreaterThan(0);
    expect(raider.hp).toBeLessThan(raider.maxHp);
  });

  it('knocks a raider out, scores it and clears it away', () => {
    const game = createPlayingGame();
    spawnEnemy(game, 'grunt', 1);
    const raider = enemies(game)[0];
    Object.assign(raider, { entering: false, x: 200, hp: 1 });
    standNextTo(game, raider);
    tap(game, 'light');
    runTicks(game, 12);
    expect(raider.state).toBe('ko');
    expect(game.score).toBeGreaterThanOrEqual(300);
    runTicks(game, 200);
    expect(enemies(game)).toHaveLength(0);
  });

  it('sweeps a crate open and eats the ration inside for 10 HP, keeping the sword', () => {
    const game = createPlayingGame();
    game.player.hp = 50;
    sweepFirstCrateOpen(game);
    expect(game.player.hp).toBe(60);
    expect(game.player.weapon.id).toBe('sword');
  });

  it('still hands over the weapon a crate holds', () => {
    const game = createPlayingGame();
    game.crates[0].item = 'spear';
    sweepFirstCrateOpen(game);
    expect(game.player.weapon).toEqual({ id: 'spear', durability: 40 });
  });

  it('hits every raider on screen with the ultimate', () => {
    const game = createPlayingGame();
    for (const side of [-1, 1, 1]) {
      spawnEnemy(game, 'grunt', side);
    }

    for (const [i, enemy] of enemies(game).entries()) {
      Object.assign(enemy, { entering: false, x: 60 + i * 60 });
    }

    game.ultMeter = 100;
    tap(game, 'ult');
    runTicks(game, 400);
    expect(enemies(game).every((enemy) => enemy.hp < enemy.maxHp)).toBe(true);
    expect(game.player.state).not.toBe('ult');
  });

  it('ends the run when the hero falls, and continues with full health', () => {
    const game = createPlayingGame();
    spawnEnemy(game, 'grunt', 1);
    game.player.hp = 1;
    const raider = enemies(game)[0];
    Object.assign(raider, { entering: false, x: game.player.x + 12, facing: -1, hasToken: true });
    raider.ai.cooldown = 0;
    runTicks(game, 400);
    expect(game.mode).toBe('over');
    continueRun(game);
    expect(game.mode).toBe('play');
    expect(game.player.hp).toBe(game.player.maxHp);
    expect(game.continues).toBe(1);
  });

  it('lets a fallen hero fight on as another Shade, keeping the run and the weapon in hand', () => {
    const game = createPlayingGame();
    Object.assign(game, { score: 900, ultMeter: 70 });
    setWeapon(game, game.player, 'spear');
    game.player.hp = 0;
    game.mode = 'over';
    continueAs(game, 'antler');
    expect(game.settings.hero).toBe('antler');
    expect(game.mode).toBe('play');
    expect(game.player.hp).toBe(game.player.maxHp);
    expect(game).toMatchObject({ score: 900, ultMeter: 70, continues: 1 });
    expect(movesetOf(game, game.player)).toBe(heroMoves('antler', 'spear'));
    expect(game.floaters.at(-1).text).toBe('Antler Spirit Shade');
    runTicks(game, 120);
    expect(game.player.state).not.toBe('ko');
  });

  it('takes a life for every fall and ends the run for good after the sixth', () => {
    const game = createPlayingGame();
    expect(game.lives).toBe(6);
    for (let lives = 5; lives > 0; lives--) {
      fall(game);
      expect(game).toMatchObject({ mode: 'over', lives });
      continueRun(game);
      expect(game.mode).toBe('play');
    }

    fall(game);
    expect(game).toMatchObject({ mode: 'over', lives: 0, continues: 5 });
    continueRun(game);
    continueAs(game, 'blue');
    expect(game).toMatchObject({ mode: 'over', lives: 0, continues: 5 });
    expect(game.settings.hero).toBe('moss');
  });

  it('carries the lives into the next mission, gives none back on a restart and six on a new run', () => {
    const game = createPlayingGame();
    fall(game);
    continueRun(game);
    fall(game);
    continueRun(game);
    enterNextMission(game);
    expect(game).toMatchObject({ missionIndex: 1, lives: 4 });
    restartRun(game);
    expect(game).toMatchObject({ missionIndex: 1, lives: 4, mode: 'play' });
    playFromStart(game);
    expect(game).toMatchObject({ missionIndex: 0, lives: 6, continues: 0, mode: 'play' });
  });

  function felledBoss(game, kind) {
    spawnEnemy(game, kind, 1);
    const boss = game.boss;
    Object.assign(boss, { entering: false, surfacing: 0, x: 200, hp: 1 });
    game.player.x = boss.x - 20;
    game.player.facing = 1;
    game.ultMeter = ULT_MAX;
    tap(game, 'heavy');
    runTicks(game, 60);

    return boss;
  }

  it("moves on to the next mission when the mission's boss goes down", () => {
    const game = createPlayingGame();
    const boss = felledBoss(game, 'khan');
    expect(boss.state).toBe('ko');
    // the hero first has the loot time to fetch the chest's loot, then the clear sums it up
    expect(game.lootTime).toBeGreaterThan(0);
    expect(game.banner.text).toBe('Gravel Khan down');
    const score = game.score;
    runTicks(game, TO_NEXT_MISSION);
    expect(game.mode).toBe('play');
    expect(game.missionIndex).toBe(1);
    expect(game.score).toBeGreaterThanOrEqual(score);
    expect(game.records).toMatchObject({ bestScore: game.score });
  });

  it('walks on from the fallen Warden Ox into Angkor Wat instead of ending the game', () => {
    const game = createPlayingGame();
    selectMission(game, 9);
    startPlay(game);
    const boss = felledBoss(game, 'brute');
    expect(boss.state).toBe('ko');
    expect(game.lootTime).toBeGreaterThan(0);
    runTicks(game, TO_NEXT_MISSION);
    expect(game.mode).toBe('play');
    expect(MISSIONS[game.missionIndex].name).toBe('Angkor Wat');
    expect(game.terrain).toBe(MISSIONS[10].terrain);
  });

  it('walks on from the False Naga once it has sunk and freed the water it held back', () => {
    const index = MISSIONS.findIndex(({ boss }) => boss === 'falseNaga');
    const game = createPlayingGame();
    selectMission(game, index);
    startPlay(game);
    spawnEnemy(game, 'falseNaga', 1);

    const { boss } = game;
    // it keeps its health up till it has shown its moves, so no one blow fells it
    knockOut(game, boss, 1);

    expect(boss.state).toBe('ko');
    expect(game.lootTime).toBeGreaterThan(0);
    runTicks(game, BREAKS_TICKS + TO_NEXT_MISSION);
    expect(game.mode).toBe('play');
    expect(game.missionIndex).toBe(index + 1);
  });

  it("clears the whole game when the last mission's boss falls", () => {
    const lastIndex = MISSIONS.length - 1;
    const game = createPlayingGame();
    selectMission(game, lastIndex);
    startPlay(game);
    // the last boss flies in over the reach of a blow from the road
    spawnEnemy(game, MISSIONS.at(-1).boss, 1);
    game.boss.entering = false;
    knockOut(game, game.boss, 1);
    runTicks(game, 60);
    expect(game.lootTime).toBeGreaterThan(0);
    runTicks(game, TO_NEXT_MISSION + TO_HIS_NICHE);
    expect(game.banner.text).toBe('All clear');
    expect(game.mode).toBe('clear');
    expect(game.missionIndex).toBe(lastIndex);
    expect(game.records).toMatchObject({ bestScore: game.score });
  });
});
