import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { openExit } from '../../../src/sim/stage/exits.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { tick } from '../../../src/sim/tick.js';
import { stand } from '../../support/ride-game.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const mission = MISSIONS.find((one) => one.theme === 'bokor');
const LOOK_AHEAD = 14;
const STEP_UP = 8;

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

// only a player's own inputs, so a gap the hero cannot cross fails the walk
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

function walkZone(index, to, limit) {
  const { game, zone } = clearedGame(index);
  stand(game, game.player, zone.left + 20);
  Object.assign(game, { arena: null, camera: { ...game.camera, x: zone.left } });

  return { reached: walkRight(game, zone.left + to, limit), goal: zone.left + to };
}

function ride(index) {
  const { game, zone } = clearedGame(index);
  openExit(game, zone);
  game.camera.x = zone.exit.fromCameraX;
  stand(game, game.player, zone.exit.x + zone.exit.width / 2);
  const hp = game.player.hp;

  runTicks(game, zone.exit.brace + zone.exit.ride + 4);

  return { game, hp };
}

describe('Bokor Mountain', () => {
  it.each([
    ['the Cliff Road, over the broken bridge, to the cable car', 0, 1050],
    ['the Chapel Heath, over the footbridge and the knoll, to the gate', 1, 1140],
    ['the Hotel Terraces, up the stair and down into the loggia', 2, 1060],
    ['the Cellars, through the cistern and the squeeze, to the goods lift', 3, 1050],
  ])('is walked across %s with a walk and a jump', (_, index, to) => {
    const { reached, goal } = walkZone(index, to, 6000);

    expect(reached).toBeGreaterThanOrEqual(goal);
  });

  it.each([
    ['the cable car up into the cloud', 0, 1],
    ['the ballroom floor down into the cellars', 2, 3],
    ['the goods lift up through the hotel onto the roof', 3, 4],
  ])('carries the heroes on %s, nobody hurt on the way', (_, index, next) => {
    const { game, hp } = ride(index);

    expect(game.stage.zoneIndex).toBe(next);
    expect(game.player.hp).toBe(hp);
  });

  it("steps up the roof's first base to the plinth under its chimney, 32 over the fight", () => {
    const { game, zone } = clearedGame(4);
    const floor = groundAt(game.terrain, zone.left + 180);

    expect(floor - groundAt(game.terrain, zone.left + 100)).toBe(16);
    expect(floor - groundAt(game.terrain, zone.left + 116)).toBe(32);
  });

  it("ends on the roof with the Lamplighter, Me Chongkieng, and the beacon house's door", () => {
    expect(mission.zones.at(-1).boss).toBe('lamplighter');
    expect(mission.endWall).toBe('bokorDoor');
  });
});
