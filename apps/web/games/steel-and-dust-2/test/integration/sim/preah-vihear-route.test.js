import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { openExit } from '../../../src/sim/stage/exits.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { tick } from '../../../src/sim/tick.js';
import { stand } from '../../support/ride-game.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const mission = MISSIONS.find((one) => one.theme === 'preahVihear');
const LOOK_AHEAD = 14;
const STEP_UP = 8;

// a game on Preah Vihear with the fight of zone `index` over and its raiders gone
function clearedGame(index) {
  const game = createTestGame();
  selectMission(game, mission.index);
  startPlay(game);
  game.gateRun = null;

  const zone = mission.zones[index];
  Object.assign(game.stage, { zoneIndex: index, waveIndex: zone.waves.length - 1, spawnQueue: [] });
  game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');

  return { game, zone };
}

// the walk with only what the hero has: hold right, and jump where the road ahead rises or falls
// by more than a walked step (onto a deck, over a gap); the raiders are kept off the road
function walkRight(game, to, limit) {
  const hero = game.player;
  for (let i = 0; i < limit && hero.x < to; i++) {
    const ahead = groundAt(game.terrain, hero.x + LOOK_AHEAD);
    const blocked = Math.abs(hero.y - ahead) > STEP_UP;

    game.input.held.right = true;
    game.input.pressed.jump = blocked && !hero.airborne;
    game.input.held.jump = game.input.pressed.jump;
    game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
    game.stage.spawnQueue = [];

    tick(game);
  }

  game.input.held.right = false;

  return hero.x;
}

describe('Preah Vihear', () => {
  it('is walked across the Cliff Foot to its dock with a walk and a jump', () => {
    const { game, zone } = clearedGame(0);
    stand(game, game.player, zone.left + 20);
    Object.assign(game, { arena: null, camera: { ...game.camera, x: zone.left } });

    expect(walkRight(game, zone.exit.x + 10, 3000)).toBeGreaterThanOrEqual(zone.exit.x + 10);
  });

  it('is climbed from the rim to the gate court, over the break on the pier and the hung deck', () => {
    const { game, zone } = clearedGame(1);
    stand(game, game.player, zone.left + 20);
    Object.assign(game, { arena: null, camera: { ...game.camera, x: zone.left } });

    expect(walkRight(game, zone.left + 1200, 4000)).toBeGreaterThanOrEqual(zone.left + 1200);
    expect(game.player.y).toBe(groundAt(game.terrain, game.player.x));
  });

  it('is walked along the causeway over the broken span to the scaffold lift', () => {
    const { game, zone } = clearedGame(2);
    stand(game, game.player, zone.left + 20);
    Object.assign(game, { arena: null, camera: { ...game.camera, x: zone.left } });

    expect(walkRight(game, zone.exit.x + 10, 5000)).toBeGreaterThanOrEqual(zone.exit.x + 10);
  });

  it('rides the basket up the cliff onto the rim of the Gate Stairs, nobody hurt on the way', () => {
    const { game, zone } = clearedGame(0);
    openExit(game, zone);
    game.camera.x = zone.exit.fromCameraX;
    stand(game, game.player, zone.exit.x + zone.exit.width / 2);
    const hp = game.player.hp;

    runTicks(game, zone.exit.brace + zone.exit.ride + 4);

    expect(game.stage.zoneIndex).toBe(1);
    expect(game.player.hp).toBe(hp);

    game.player.x -= 300;
    runTicks(game, 60);
    expect(game.camera.x).toBeGreaterThanOrEqual(zone.exit.toCameraX);
  });

  it('rides the scaffold lift up the great wall onto the Cliff Edge', () => {
    const { game, zone } = clearedGame(2);
    openExit(game, zone);
    game.camera.x = zone.exit.fromCameraX;
    stand(game, game.player, zone.exit.x + zone.exit.width / 2);
    const hp = game.player.hp;

    runTicks(game, zone.exit.brace + zone.exit.ride + 4);

    expect(game.stage.zoneIndex).toBe(3);
    expect(game.player.hp).toBe(hp);
    expect(mission.zones[3].boss).toBe('khleng');
  });
});
