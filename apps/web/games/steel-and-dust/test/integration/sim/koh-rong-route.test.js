import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { openExit } from '../../../src/sim/stage/exits.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { rideDirection } from '../../../src/sim/stage/ride-motion.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { tick } from '../../../src/sim/tick.js';
import { stand } from '../../support/ride-game.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const mission = MISSIONS.find((one) => one.theme === 'kohRong');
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

  runTicks(game, zone.exit.brace + 2);

  const direction = rideDirection(game.stage.exit);

  runTicks(game, zone.exit.ride + 2);

  return { game, hp, direction };
}

describe('Koh Rong', () => {
  it.each([
    [
      'Sunset Beach, over the dune, the gully and the boulders, and over the punts to the village',
      0,
      1480,
    ],
    ['the Stilt Village, over the open sea and down to the fish market', 1, 1140],
    ['the Long Pier, over its broken span, to the hoist', 2, 880],
    ['Lighthouse Hill, over the rope bridge and up the long stair, to the lamp lift', 3, 1060],
  ])('is walked across %s with a walk and a jump', (_, index, to) => {
    const { reached, goal } = walkZone(index, to, 6000);

    expect(reached).toBeGreaterThanOrEqual(goal);
  });

  it.each([
    ['the hoist up the headland', 2, 3, 1],
    ['the lamp lift down through the rock to the cove', 3, 4, -1],
  ])('carries the heroes on %s, nobody hurt on the way', (_, index, next, way) => {
    const { game, hp, direction } = ride(index);

    expect(direction).toBe(way);
    expect(game.stage.zoneIndex).toBe(next);
    expect(game.player.hp).toBe(hp);
  });

  it.each([
    ['the hoist', 2],
    ['the lamp lift', 3],
  ])(
    'lights %s by itself once its zone is clear, and rides it when the hero steps on',
    (_, index) => {
      const { game, zone } = clearedGame(index);

      game.covers.forEach((cover) => Object.assign(cover, { hider: null, claim: null }));
      stand(game, game.player, zone.exit.x + zone.exit.width / 2);
      game.camera.x = zone.exit.fromCameraX;
      game.arena = { left: zone.exit.fromCameraX, right: zone.right };

      runTicks(game, 120);

      expect(game.stage.exit).not.toBeNull();

      runTicks(game, zone.exit.brace + zone.exit.ride + 200);

      expect(game.stage.zoneIndex).toBe(index + 1);
    },
  );

  it.each([
    ['the hoist', 2],
    ['the lamp lift', 3],
  ])('stands a hero who boarded %s running, his key still held, for the whole ride', (_, index) => {
    const { game, zone } = clearedGame(index);
    openExit(game, zone);
    game.camera.x = zone.exit.fromCameraX;
    stand(game, game.player, zone.exit.x + zone.exit.board - 12);

    game.input.held.right = true;

    const states = new Set();
    const limit = zone.exit.brace + zone.exit.ride + 40;
    for (let step = 0; step < limit && game.stage.exit; step++) {
      tick(game);
      if (game.stage.exit?.phase === 'ride' && game.stage.exit.time > 1) {
        states.add(game.player.state);
      }
    }

    expect([...states]).toEqual(['idle']);
  });

  it('shows the Anchor Chief standing at ease on his deck as the lamp lift comes down', () => {
    const { game, zone } = clearedGame(3);

    openExit(game, zone);
    game.camera.x = zone.exit.fromCameraX;
    stand(game, game.player, zone.exit.x + zone.exit.width / 2);

    runTicks(game, 2);

    const chief = game.fighters.find((fighter) => fighter.side === 'enemy');
    const startedAt = chief.animTime;

    runTicks(game, zone.exit.ride - 20);

    expect(game.stage.exit.phase).toBe('ride');
    expect(chief.state).toBe('idle');
    expect(chief.vx).toBe(0);
    expect(chief.animTime).toBeGreaterThan(startedAt);
  });

  it('jams the lamp lift once on its way down, the screen shaking', () => {
    const { game, zone } = clearedGame(3);
    openExit(game, zone);
    game.camera.x = zone.exit.fromCameraX;
    stand(game, game.player, zone.exit.x + zone.exit.width / 2);

    const heard = [];
    game.io.sfx = (key) => heard.push(key);

    runTicks(game, zone.exit.brace + 2);

    expect(game.stage.exit.jolted).toBe(false);

    runTicks(game, zone.exit.ride - 40);

    expect(game.stage.exit.jolted).toBe(true);
    expect(heard).toContain('heavy');
  });

  it('climbs out of the gully under the rope bridge by jumping up through it', () => {
    const { game, zone } = clearedGame(3);
    const gully = groundAt(game.terrain, zone.left + 400);
    const bridge = game.terrain.platforms.find((deck) => deck.x === zone.left + 352);

    expect(gully - bridge.y).toBe(48);
  });

  it("opens on Bokor's door turned round and ends at the keeper's storehouse with the Anchor Chief", () => {
    expect(mission.entry).toBe('bokorDoorOut');
    expect(mission.zones.at(-1).boss).toBe('yutthka');
    expect(mission.endWall).toBe('kohRongDoor');
  });

  it("stands both doors on one flat ground line, like mission 1's", () => {
    const { terrain, length } = mission;

    expect(groundAt(terrain, 0)).toBe(groundAt(terrain, 60));
    expect(groundAt(terrain, length - 48)).toBe(groundAt(terrain, length));
  });
});
