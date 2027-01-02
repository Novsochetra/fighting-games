import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { GYRO } from '../../../src/data/lake-hazards.js';
import { dropBomb } from '../../../src/sim/hazards/gyro-bombs.js';
import { launchGyro } from '../../../src/sim/hazards/gyro.js';
import { updateLakeRaid } from '../../../src/sim/hazards/lake-raid.js';
import { launchRaiderBoat } from '../../../src/sim/hazards/raider-boat-launch.js';
import { groundAt, waterAt } from '../../../src/sim/stage/terrain.js';
import {
  createChaseGame,
  createLakeGame,
  hold,
  holdAlive,
  raiderOn,
  zoneNamed,
} from '../../support/lake-game.js';
import { seededRandom } from '../../support/seeded-random.js';
import { tap } from '../../support/test-game.js';

const originalRandom = Math.random;

function keepZone(game, label) {
  const index = game.stage.zoneIndex;
  const zone = zoneNamed(label);
  Object.assign(game.stage, { zoneIndex: index, spawnQueue: [] });
  game.arena = { left: zone.left, right: zone.right };
  game.camera.x = game.player.x - 150;
}

describe('the Tonle Sap obstacles in play', () => {
  beforeEach(() => {
    Math.random = seededRandom(7);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('haul a hero out on a bank, a little hurt, when he falls between two boats', () => {
    const { game } = createLakeGame();
    const gap = game.terrain.water.find((span) => !span.lake);
    const middle = (gap.from + gap.to) / 2;
    Object.assign(game.player, { x: middle, y: gap.level - 20, airborne: true });
    keepZone(game, 'Stilt Village');
    const { hp } = game.player;

    hold(game, 90);

    expect(game.player.hp).toBeLessThan(hp);
    expect(game.player.hp).toBeGreaterThan(hp / 2);
    expect(waterAt(game.terrain, game.player.x)).toBe(null);
  });

  it('ring out a raider knocked in between two boats', () => {
    const { game } = createLakeGame();
    const gap = game.terrain.water.find((span) => !span.lake);
    const middle = (gap.from + gap.to) / 2;
    Object.assign(game.player, { x: gap.from - 60, y: groundAt(game.terrain, gap.from - 60) });
    const raider = raiderOn(game, 'grunt', { x: middle, y: gap.level - 20 });
    Object.assign(raider, { airborne: true, state: 'hurt' });
    keepZone(game, 'Stilt Village');

    holdAlive(game, 90);

    expect(raider.state === 'ko' || raider.removed).toBe(true);
  });

  it('send logs and the gyrocopter at the convoy while it sails, the gyrocopter bombing', () => {
    const { game, sounds } = createChaseGame();

    holdAlive(game, GYRO.first + 400);
    const raid = game.lakeRaid;
    expect(raid.clock).toBe(GYRO.first + 400);
    expect(raid.passes).toBe(1);
    expect(sounds.filter((key) => key === 'sizzle')).toHaveLength(GYRO.bombs);
    expect(sounds.filter((key) => key === 'boom' || key === 'splash').length).toBeGreaterThan(
      GYRO.bombs,
    );
  });

  it('keep the raid off while the convoy waits at the bank', () => {
    const { game } = createChaseGame();
    game.boats.forEach((boat) => Object.assign(boat, { sailing: false }));
    game.player.x = game.boats[0].x - 30;
    game.camera.x = game.arena.left;

    holdAlive(game, GYRO.first + 10);
    expect(game.lakeRaid.clock).toBe(0);
    expect(game.lakeRaid.gyro).toBe(null);
  });

  it('stop the raid once the convoy is moored at the far bank', () => {
    const { game } = createChaseGame();
    for (const boat of game.boats) {
      boat.x = boat.mooring;
    }

    holdAlive(game, GYRO.first + 10);
    expect(game.lakeRaid.clock).toBe(0);
    expect(game.lakeRaid.logs).toEqual([]);
  });

  it("let the hero sink a raiders' engine boat alongside with three swings at its hull", () => {
    const { game } = createChaseGame();
    launchRaiderBoat(game, { kind: 'grunt', side: 1 });
    const boat = game.boats.at(-1);
    for (let i = 0; i < 300 && boat.state !== 'docked'; i++) {
      holdAlive(game, 1);
    }

    game.fighters = [game.player];
    boat.wait = -1000;
    expect(boat.state).toBe('docked');

    for (let i = 0; i < 8 && boat.state !== 'sinking'; i++) {
      Object.assign(game.player, { x: boat.x - 16, y: boat.target.y, facing: 1, airborne: false });
      tap(game, 'light');
      holdAlive(game, 24);
    }

    expect(boat.state === 'sinking' || boat.gone).toBe(true);
  });

  it('let the hero bring down a low pass of the gyrocopter with two jumping blows', () => {
    const { game } = createChaseGame();
    game.lakeRaid.passes = 1;
    launchGyro(game);
    const gyro = Object.assign(game.lakeRaid.gyro, { bombs: 0 });
    expect(gyro.y).toBe(GYRO.lowY);

    for (let jumpNo = 0; jumpNo < 4 && gyro.state === 'flying'; jumpNo++) {
      tap(game, 'jump');
      for (let i = 0; i < 40; i++) {
        gyro.x = game.player.x + 18;
        if (i === 9) {
          tap(game, 'light');
        } else {
          holdAlive(game, 1);
        }
      }

      gyro.cooldown = 0;
    }

    expect(gyro.state).not.toBe('flying');
  });

  it('leave a bomb burning on the deck it hits, setting a raider in the flames alight', () => {
    const { game, deck } = createChaseGame();
    const raider = raiderOn(game, 'grunt', { x: deck.x + 70, y: deck.y });
    raider.hp = 9999;
    dropBomb(game, { x: deck.x + 70, y: 176 });
    game.lakeRaid.bombs[0].vx = 0;

    for (let i = 0; i < 12; i++) {
      game.stage.spawnQueue = [];
      updateLakeRaid(game);
    }

    expect(game.lakeRaid.fires).toHaveLength(1);
    Object.assign(raider, {
      x: deck.x + 70,
      y: deck.y,
      airborne: false,
      state: 'idle',
      removed: false,
    });
    updateLakeRaid(game);
    const burning = game.summons.some(
      (summon) => summon.kind === 'burn' && summon.target === raider,
    );
    expect(burning).toBe(true);
  });

  it('let a hero smash a jar in the market for its coins', () => {
    const { game } = createLakeGame();
    const jar = game.breakables.find(
      (thing) => thing.kind === 'jar' && zoneNamed('Floating Market').left < thing.x,
    );
    Object.assign(game.player, { x: jar.x - 20, y: jar.y, facing: 1 });
    keepZone(game, 'Floating Market');

    tap(game, 'light');
    hold(game, 20);

    expect(jar.broken).toBe(true);
    expect(game.loot.length + game.coins).toBeGreaterThan(0);
  });
});
