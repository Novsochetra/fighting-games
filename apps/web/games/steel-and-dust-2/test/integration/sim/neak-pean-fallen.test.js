import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { startCoop } from '../../../src/sim/coop/partner.js';
import { openExit } from '../../../src/sim/stage/exits.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { stand } from '../../support/ride-game.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const VIEW = 384;
const road = (theme) => MISSIONS.find((one) => one.theme === theme);

function pairOn(mission, scene, offsets) {
  const game = createTestGame();
  startCoop(game, 'ember');
  selectMission(game, mission.index);
  startPlay(game);
  game.gateRun = null;

  const index = scene ? mission.zones.findIndex((zone) => zone.scene === scene) : 0;
  const zone = mission.zones[index];
  Object.assign(game.stage, { zoneIndex: index, waveIndex: zone.waves.length - 1, spawnQueue: [] });
  game.arena = { left: zone.left, right: zone.right };
  runTicks(game, 2);
  [game.player, game.partner].forEach((hero, i) => stand(game, hero, zone.left + offsets[i]));
  game.camera.x = zone.left + offsets[0] - VIEW / 2;

  return { game, zone };
}

function knockOutForGood(game, hero) {
  game.lives = 1;
  hero.hp = 0;
  knockOut(game, hero, 1);
  for (let i = 0; i < 400 && !hero.out; i++) {
    runTicks(game, 1);
  }
}

// kept from every fight, and the wave that would come held back
function quietly(game, ticks) {
  for (let i = 0; i < ticks; i++) {
    game.stage.waveDelay = 0;
    game.fighters = game.fighters.filter(({ side }) => side === 'player');
    runTicks(game, 1);
  }
}

// down the road in steps the camera can follow
function moveDownRoad(game, hero, to) {
  while (hero.x < to - 1) {
    stand(game, hero, Math.min(to, hero.x + 60));
    quietly(game, 16);
  }
}

describe('a hero of two who falls for good on this road', () => {
  const pair = [300, 330];

  it.each([
    ['player', 'partner'],
    ['partner', 'player'],
  ])('does not hold the other back: the %s falls, the %s goes on', (down, up) => {
    const { game, zone } = pairOn(road('neakPean'), 'causeway', pair);
    knockOutForGood(game, game[down]);
    const laid = game[down].x;
    moveDownRoad(game, game[up], zone.left + 760);

    expect(game[up].x).toBeCloseTo(zone.left + 760, 0);
    expect(game.camera.x + VIEW).toBeGreaterThan(game[up].x + 120);
    expect(game[down].x).toBeCloseTo(laid, 0);
    expect(game[down].state).toBe('ko');
  });

  it.each([
    ['lies on its deck to the end', 40, true],
    ['stays where he lay', -120, false],
  ])('%s when the other rides on', (_, offset, isAboard) => {
    const { game, zone } = pairOn(road('neakPean'), 'pools', pair);
    const { exit } = zone;
    game.camera.x = exit.fromCameraX;
    stand(game, game.player, exit.x - 60);
    stand(game, game.partner, exit.x - 80);
    openExit(game, zone);
    knockOutForGood(game, game.partner);
    const laid = exit.x + offset;
    game.partner.x = laid;
    stand(game, game.player, exit.x + exit.width / 2);
    runTicks(game, 200);

    expect(game.stage.exit.phase).toBe('ride');
    expect(game.partner.state).toBe('ko');
    expect(game.partner.x).toBeCloseTo(laid + (isAboard ? exit.shift : 0), 0);
  });

  it('is up again before the ride sets off, if a life is left', () => {
    const { game, zone } = pairOn(road('neakPean'), 'pools', pair);
    const { exit } = zone;
    game.camera.x = exit.fromCameraX;
    stand(game, game.player, exit.x + exit.width / 2);
    stand(game, game.partner, exit.x - 24);
    openExit(game, zone);
    game.partner.hp = 0;
    knockOut(game, game.partner, 1);
    for (let i = 0; i < 600 && game.partner.state === 'ko'; i++) {
      runTicks(game, 1);
    }

    expect(game.stage.exit.phase).toBe('wait');
    expect(game.partner.hp).toBe(game.partner.maxHp);
  });

  it('gets up beside the other once the road is won, wherever he lay', () => {
    const { game, zone } = pairOn(road('neakPean'), 'causeway', pair);
    knockOutForGood(game, game.partner);
    moveDownRoad(game, game.player, zone.left + 760);
    game.lootTime = 1;
    runTicks(game, 2);

    expect(game.partner.out).toBe(false);
    expect(Math.abs(game.partner.x - game.player.x)).toBeLessThan(40);
    expect(game.partner.y).toBe(game.player.y);
  });

  it('leaves the other roads as they are', () => {
    const { game } = pairOn(MISSIONS[0], null, [200, 230]);
    knockOutForGood(game, game.partner);
    const laid = game.partner.x;
    moveDownRoad(game, game.player, laid + 300);
    quietly(game, 200);

    expect(game.camera.x).toBeLessThan(game.partner.x);
    expect(game.camera.x).toBeCloseTo((game.player.x + game.partner.x) / 2 - VIEW / 2, 0);
  });
});
