import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { openExit } from '../../../src/sim/stage/exits.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { groundAt, platformUnder } from '../../../src/sim/stage/terrain.js';
import { tick } from '../../../src/sim/tick.js';
import { stand } from '../../support/ride-game.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const mission = MISSIONS.find((one) => one.theme === 'kohKer');
const LOOK_AHEAD = 14;
const STEP_UP = 8;

// a game on Koh Ker with the fight of zone `index` over, its raiders gone and none left hiding
function clearedGame(index) {
  const game = createTestGame();
  selectMission(game, mission.index);
  startPlay(game);
  game.gateRun = null;

  const zone = mission.zones[index];
  Object.assign(game.stage, { zoneIndex: index, waveIndex: zone.waves.length - 1, spawnQueue: [] });
  game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
  game.covers.forEach((cover) => Object.assign(cover, { hider: null }));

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

function walkZone(index, to, limit, cleared = {}) {
  const { game, zone } = clearedGame(index);
  Object.assign(game, cleared);
  stand(game, game.player, zone.left + 20);
  Object.assign(game, { arena: null, camera: { ...game.camera, x: zone.left } });

  return { game, zone, reached: walkRight(game, to(zone), limit) };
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

describe('Koh Ker', () => {
  it('is walked along the Jungle Road over the bank, the gully and the ruin to the moat', () => {
    const { reached } = walkZone(0, (zone) => zone.right - 40, 4000);

    expect(reached).toBeGreaterThanOrEqual(mission.zones[0].right - 40);
  });

  // the palisade in the Red Gate stands until it is broken down: here it already is
  it('is crossed over the moat, its piers and the islet, to the hoist', () => {
    const { zone, reached } = walkZone(1, (one) => one.exit.x + 10, 6000, { fences: [] });

    expect(reached).toBeGreaterThanOrEqual(zone.exit.x + 10);
  });

  it('is climbed over the torn tier and the higher terrace to the derrick', () => {
    const { zone, reached } = walkZone(2, (one) => one.exit.x + 10, 6000);

    expect(reached).toBeGreaterThanOrEqual(zone.exit.x + 10);
  });

  it('rides the hoist, the pedestal and the last lift up, nobody hurt on the way', () => {
    for (const [index, next] of [
      [1, 2],
      [2, 3],
      [3, 4],
    ]) {
      const { game, hp } = ride(index);

      expect(game.stage.zoneIndex).toBe(next);
      expect(game.player.hp).toBe(hp);
    }
  });

  it('sets the heroes down on the pedestal, left hanging flush with the terrace edge', () => {
    for (const index of [2, 3]) {
      const { game } = ride(index);
      const { player } = game;

      expect(platformUnder(game.terrain, player.x, player.y)?.kind).toBe('kkPedestalRest');
    }
  });

  it('ends at the summit with Me Thmor, in the Rust Colossus body for now', () => {
    expect(mission.zones.at(-1).boss).toBe('thmor');
    expect(mission.endWall).toBe('kohKerDoor');
    expect(mission.entry).toBe('kohKerEntryDoorOut');
  });
});
