import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { GROUND_Y, VIEW_WIDTH } from '../../../src/config.js';
import { AP_ARRIVAL } from '../../../src/data/ap.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { openReleasedRoad, openWholeRoad } from '../../../src/data/missions/road.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import {
  enterNextMission,
  restartRun,
  selectMission,
  startPlay,
} from '../../../src/sim/stage/flow.js';
import { showBossCard, spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { isFinalBoss, isMissionBoss } from '../../../src/sim/stage/mission.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
// a boss let in at the screen's edge is on it by then
const COMES_IN = 120;
const standing = (game) =>
  game.fighters.filter((fighter) => fighter.side === 'enemy' && fighter.state !== 'ko');

function playMission(index) {
  const game = createTestGame();
  selectMission(game, index);
  startPlay(game);

  return game;
}

// the hero is carried straight to a spot, so no raider can knock the test off course
function standAt(game, x, ticks = 60) {
  for (let i = 0; i < ticks; i++) {
    game.player.x = x;
    game.player.hp = game.player.maxHp;
    runTicks(game, 1);
  }
}

function beatWave(game) {
  standAt(game, game.player.x, 160);
  for (const enemy of standing(game)) {
    knockOut(game, enemy, 1);
  }

  standAt(game, game.player.x, 20);
}

describe('missions and their zones', () => {
  beforeEach(() => {
    Math.random = seededRandom(11);
  });
  afterEach(() => {
    Math.random = originalRandom;
    openWholeRoad();
  });

  it('scrolls a wide zone with the hero and holds each wave until the hero walks up to it', () => {
    const game = playMission(1);
    const zone = MISSIONS[1].zones[0];
    standAt(game, zone.at + 4);
    expect(game.arena).toEqual({ left: zone.left, right: zone.right });
    expect(game.stage.waveIndex).toBe(0);
    beatWave(game);
    standAt(game, zone.at + 4, 200);
    expect(game.stage.waveIndex).toBe(0);
    expect(standing(game)).toHaveLength(0);
    standAt(game, zone.waves[1].at + 4, 160);
    expect(game.stage.waveIndex).toBe(1);
    expect(game.camera.x).toBeGreaterThan(zone.left);
    expect(standing(game).length).toBeGreaterThan(0);
  });

  it('pins the camera to one screen for the last wave, then opens the road', () => {
    const game = playMission(1);
    const zone = MISSIONS[1].zones[0];
    standAt(game, zone.at + 4);
    beatWave(game);
    standAt(game, zone.waves[1].at + 4, 80);
    beatWave(game);
    standAt(game, zone.waves[2].at + 4, 80);
    expect(game.stage.waveIndex).toBe(2);
    expect(game.arena).toEqual({ left: zone.right - VIEW_WIDTH, right: zone.right });
    beatWave(game);
    standAt(game, game.player.x, 60);
    expect(game.arena).toBeNull();
    expect(game.stage.zoneIndex).toBe(1);
    expect(game.banner.text).toBe('Go!');
  });

  it('keeps the fight on the screen: raiders walk in from just past its edges', () => {
    const game = playMission(1);
    const zone = MISSIONS[1].zones[0];
    standAt(game, zone.at + 4);
    standAt(game, zone.waves[1].at + 4, 40);
    const edges = [game.camera.x - 18, game.camera.x + VIEW_WIDTH + 18];
    const before = game.fighters.length;
    spawnEnemy(game, 'grunt', -1);
    spawnEnemy(game, 'grunt', 1);
    const added = game.fighters.slice(before).map((enemy) => enemy.x);
    expect(added).toEqual(edges);
  });

  it('starts the next mission fresh but keeps the score, clock, continues and ULT bar', () => {
    const game = playMission(0);
    Object.assign(game, { score: 4200, playTime: 999, continues: 1, ultMeter: 60 });
    game.player.hp = 3;
    enterNextMission(game);
    expect(game.missionIndex).toBe(1);
    expect(game).toMatchObject({ score: 4200, playTime: 999, continues: 1, ultMeter: 60 });
    expect(game.player.hp).toBe(game.player.maxHp);
    expect(game.fighters).toEqual([game.player]);
    expect(game.crates.map((crate) => crate.x)).toEqual(MISSIONS[1].crates.map((crate) => crate.x));
    expect(game.banner).toMatchObject({ text: 'Mission 2', sub: 'Old Grove' });
  });

  it('restarts the mission the hero is on, not the first one', () => {
    const game = playMission(3);
    game.score = 900;
    restartRun(game);
    expect(game.missionIndex).toBe(3);
    expect(game.score).toBe(0);
    expect(game.banner).toMatchObject({ text: 'Mission 4', sub: 'Raider Camp' });
  });

  it("names a returning boss a mid-boss, the mission boss a boss and the last mission's boss the final boss", () => {
    const hollow = playMission(5);
    spawnEnemy(hollow, 'khan', 1);
    expect(hollow.banner.sub).toBe('Mid-boss');
    spawnEnemy(hollow, 'gnoll', 1);
    expect(hollow.banner.sub).toBe('Boss');
    const fortress = playMission(9);
    spawnEnemy(fortress, 'brute', 1);
    expect(fortress.banner.sub).toBe('Boss');
    const bayon = playMission(11);
    spawnEnemy(bayon, 'brute', 1);
    expect(bayon.banner).toMatchObject({ text: 'Warden Ox', sub: 'Mid-boss' });
    spawnEnemy(bayon, 'guardian', 1);
    expect(bayon.banner).toMatchObject({ text: 'Bayon Guardian', sub: 'Boss' });

    const last = playMission(MISSIONS.length - 1);
    spawnEnemy(last, MISSIONS.at(-1).boss, 1);
    expect(isFinalBoss(last, last.boss)).toBe(true);
    showBossCard(last, last.boss);
    const { name: text } = ENEMY_TYPES[last.boss.kind];
    expect(last.banner).toMatchObject({ text, sub: 'Final boss' });
  });

  it('names the False Naga only once it is seen, so the card of its mission is still up till then', () => {
    const island = playMission(MISSIONS.findIndex(({ boss }) => boss === 'falseNaga'));
    spawnEnemy(island, 'falseNaga', 1);
    expect(isMissionBoss(island, island.boss)).toBe(true);
    expect(island.banner.sub).toBe('Neak Pean');
  });

  it('announces the Ap only once she has come down out of the trees', () => {
    const court = playMission(MISSIONS.findIndex(({ boss }) => boss === 'ap'));
    spawnEnemy(court, 'ap', 1);
    expect(court.banner?.text).not.toBe('The Ap');
    for (let i = 0; i < COMES_IN + AP_ARRIVAL.card && court.banner?.text !== 'The Ap'; i++) {
      runTicks(court, 1);
    }

    expect(court.banner).toMatchObject({ text: 'The Ap', sub: 'Boss' });
  });

  it('announces her as the final boss where her road is the last', () => {
    openReleasedRoad(['bengMealea']);
    const moat = playMission(MISSIONS.findIndex(({ theme }) => theme === 'bengMealea'));
    spawnEnemy(moat, 'ap', 1);
    for (let i = 0; i < COMES_IN + AP_ARRIVAL.card && moat.banner?.sub !== 'Final boss'; i++) {
      runTicks(moat, 1);
    }

    expect(moat.banner).toMatchObject({ text: 'The Ap', sub: 'Final boss' });
  });

  it('climbs the Bakan to a sanctuary above the road, where the Naga Raja fights', () => {
    const game = playMission(10);
    const zones = MISSIONS[10].zones;
    const sanctuary = zones.at(-1);
    const floor = groundAt(game.terrain, sanctuary.left);
    expect(floor).toBeLessThan(GROUND_Y);
    game.stage.zoneIndex = zones.length - 1;
    standAt(game, sanctuary.at + 4, 200);
    expect(game.boss.kind).toBe('naga');
    expect(game.boss.entering).toBe(false);
    let onFloor = 0;
    for (let i = 0; i < 300; i++) {
      standAt(game, sanctuary.at + 4, 1);
      expect(game.boss.y).toBeLessThanOrEqual(floor);
      onFloor += game.boss.y === floor ? 1 : 0;
    }

    expect(onFloor).toBeGreaterThan(200);
    expect(game.player.y).toBe(floor);
  });

  it("calls in the mission's own raiders while its boss fights", () => {
    const game = playMission(8);
    game.arena = { left: 0, right: VIEW_WIDTH };
    spawnEnemy(game, 'pharaoh', 1);
    game.boss.entering = false;
    standAt(game, 120, 1800);
    const helpers = game.fighters.filter(
      (fighter) => !fighter.def?.boss && fighter.side === 'enemy',
    );
    expect(helpers.length).toBeGreaterThan(0);
    for (const helper of helpers) {
      expect(MISSIONS[8].reinforcements).toContain(helper.kind);
    }
  });
});
