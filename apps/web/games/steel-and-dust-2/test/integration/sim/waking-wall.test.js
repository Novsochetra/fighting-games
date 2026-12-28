import { describe, expect, it } from 'vitest';
import { LEAVING, WAKING, WALL_STEP } from '../../../src/data/wall-soldiers.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { spawnEnemy, spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { canBeHit } from '../../../src/sim/combat/guard.js';
import { standingEnemies } from '../../../src/sim/stage/zones.js';
import { wakeSoldier } from '../../../src/sim/wall/places.js';
import { routeGame, startAt } from '../../support/route-walker.js';
import { chhmar, createWallGame } from '../../support/wall-game.js';
import { runTicks } from '../../support/test-game.js';

const lengthOf = (parts) => parts.reduce((sum, [, ticks]) => sum + ticks, 0);
const OUT = lengthOf(WAKING);

function runUntil(game, done, most = 1500) {
  for (let i = 0; i < most && !done(); i++) {
    game.player.hp = game.player.maxHp;
    runTicks(game, 1);
  }

  return done();
}

function woken(kind = 'stonespear', ahead = 90) {
  const { game, heard } = createWallGame([{ kind, ahead }]);
  const soldier = wakeSoldier(game, { kind });
  const [place] = game.wallPlaces;

  return { game, heard, soldier, place };
}

describe('a soldier waking in the wall', () => {
  it('stays in it, out of reach, until he steps down in front of his empty shape', () => {
    const { game, heard, soldier, place } = woken();
    runTicks(game, OUT - 45);

    expect(soldier).toMatchObject({ state: 'waking', y: place.y });
    expect(canBeHit(soldier)).toBe(false);
    expect(place.state).toBe('empty');

    runTicks(game, 47);
    expect(soldier.state).not.toBe('waking');
    expect(soldier.y).toBe(game.player.y);
    expect(Math.abs(soldier.x - (place.x + WALL_STEP.out))).toBeLessThan(6);
    expect(heard).toEqual(expect.arrayContaining(['relief', 'crumble', 'heavy']));
  });

  it('is how one due in a wave comes, and off the end of the screen without a carving of his', () => {
    const due = (places) => {
      const { game } = createWallGame(places);
      game.stage.spawnQueue = [{ kind: 'stonespear', side: 1, delay: 1 }];
      game.arena = { left: game.player.x - 200, right: game.player.x + 600 };
      runTicks(game, 2);

      return game.fighters.find(({ kind }) => kind === 'stonespear');
    };

    expect(due([{ kind: 'stonespear', ahead: 90 }]).state).toBe('waking');
    expect(due([]).state).not.toBe('waking');
  });

  it('then fights', () => {
    const { game, soldier } = woken();

    expect(runUntil(game, () => soldier.state === 'attack')).toBe(true);
  });
});

describe('a beaten soldier', () => {
  it('kneels where he stands and is a carving again', () => {
    const { game, soldier, place } = woken();
    runTicks(game, OUT + 5);
    const { x } = soldier;
    knockOut(game, soldier, 1);
    runTicks(game, 40);

    expect(soldier).toMatchObject({ state: 'ko', airborne: false, removed: false });
    expect(Math.abs(soldier.x - x)).toBeLessThan(20);
    expect(runUntil(game, () => place.state === 'filling')).toBe(true);
    expect(runUntil(game, () => place.state === 'asleep')).toBe(true);
    expect(game.fighters).not.toContain(soldier);
    expect(place.soldier).toBeNull();
  });

  it('comes down first when he was struck into the air', () => {
    const { game, soldier, place } = woken();
    runTicks(game, OUT + 5);
    Object.assign(soldier, { airborne: true, vy: -3 });
    knockOut(game, soldier, 1);

    expect(soldier.airborne).toBe(true);
    expect(runUntil(game, () => place.state === 'asleep')).toBe(true);
  });

  it('goes as light on a road without a wall', () => {
    const { game } = createWallGame();
    const guest = spawnRaiderAt(game, 'stoneshield', { x: game.player.x + 80, y: game.player.y });
    knockOut(game, guest, 1);

    expect(runUntil(game, () => !game.fighters.includes(guest), 400)).toBe(true);
  });

  it('can be woken again from the same carving', () => {
    const { game, soldier, place } = woken();
    runTicks(game, OUT + 5);
    knockOut(game, soldier, 1);
    runUntil(game, () => place.state === 'asleep');

    expect(wakeSoldier(game, { kind: 'stonespear' })).not.toBeNull();
  });
});

describe('the end of a last fight', () => {
  function lastWave() {
    const mission = chhmar();
    const zoneIndex = mission.zones.findIndex(({ scene }) => scene === 'gallery');
    const { game } = routeGame('banteayChhmar', zoneIndex);
    const [place] = game.wallPlaces
      .filter(({ kind, zone }) => kind === 'stoneshield' && zone === zoneIndex)
      .slice(-1);
    startAt(game, place.x - 90);
    const { left, right, waves } = mission.zones[zoneIndex];
    Object.assign(game.stage, { zoneIndex, waveIndex: waves.length - 1, spawnQueue: [] });
    game.arena = { left, right };
    // those who hid for the waves before have long come out
    game.covers.forEach((cover) => {
      cover.hider = null;
    });
    runTicks(game, 1);
    const soldier = wakeSoldier(game, { kind: 'stoneshield', near: place.x });
    const raider = spawnRaiderAt(game, 'knife', { x: place.x - 40, y: game.player.y });

    return { game, soldier, place, raider };
  }

  it('is not yet while a raider stands', () => {
    const { game, soldier } = lastWave();
    runTicks(game, OUT + 120);

    expect(soldier.goingHome).toBeUndefined();
  });

  it('sends the soldiers home unbeaten once the raiders are down', () => {
    const { game, soldier, place, raider } = lastWave();
    runTicks(game, OUT + 5);
    knockOut(game, raider, 1);

    expect(runUntil(game, () => soldier.goingHome?.parts === LEAVING)).toBe(true);
    expect(soldier.hp).toBe(soldier.maxHp);
    // the road opens only once he is back in the wall
    expect(standingEnemies(game)).toBe(1);
    expect(runUntil(game, () => place.state === 'asleep')).toBe(true);
    expect(game.fighters).not.toContain(soldier);
  });
});

describe('the drummer in a fight', () => {
  it('keeps away from the hero, beats and never strikes', () => {
    const { game } = createWallGame();
    spawnEnemy(game, 'stonedrum', 1);
    const drummer = game.fighters.find(({ kind }) => kind === 'stonedrum');
    const moves = new Set();
    const { hp } = game.player;
    for (let i = 0; i < 900; i++) {
      runTicks(game, 1);
      moves.add(drummer.move?.id);
    }

    expect([...moves].filter(Boolean)).toEqual(['wallBeat']);
    expect(drummer.beats).toBeGreaterThan(3);
    expect(game.player.hp).toBe(hp);
    expect(Math.abs(drummer.x - game.player.x)).toBeGreaterThan(60);
  });
});
