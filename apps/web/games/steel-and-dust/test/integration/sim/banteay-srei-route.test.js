import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { openExit } from '../../../src/sim/stage/exits.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { floorBelow, groundAt, platformUnder } from '../../../src/sim/stage/terrain.js';
import { tick } from '../../../src/sim/tick.js';
import { stand } from '../../support/ride-game.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const mission = MISSIONS.find((one) => one.theme === 'banteaySrei');
const LOOK_AHEAD = 14;
const STEP_UP = 8;
const JUMP_UP = 32;
// the end door's picture covers about the last hundred columns of the road, its steps among them
const DOOR_RUN = 120;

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

// only a player's own inputs, so a gap the hero cannot cross fails the walk: he jumps where the
// floor ahead (a deck within a jump over him, or the road) rises or falls by more than a step
function walkRight(game, to, limit) {
  const hero = game.player;
  for (let i = 0; i < limit && hero.x < to; i++) {
    const ahead = floorBelow(game.terrain, hero.x + LOOK_AHEAD, hero.y - JUMP_UP);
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

function walkZone(index, from, to) {
  const { game, zone } = clearedGame(index);
  stand(game, game.player, zone.left + from);
  Object.assign(game, { arena: null, camera: { ...game.camera, x: zone.left } });

  return { game, reached: walkRight(game, zone.left + to, 6000), goal: zone.left + to };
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

const groundOf = (zone, offset) => groundAt(mission.terrain, zone.left + offset);

describe('Banteay Srei', () => {
  it.each([
    [
      'the Moat Causeway, over its piers, the plank bridge and the boat, to the outer gate',
      0,
      1110,
    ],
    ['the Gate Wall, up onto the wall-walk and over the breach, into the sunk court', 1, 1050],
    ['the Burning Galleries, over the roof and the decks, to the block hoist', 2, 1050],
    ['the Library Terraces, up into the library court and down to the inner gate', 3, 740],
  ])('is walked across %s with a walk and a jump, unhurt', (_, index, to) => {
    const { game, reached, goal } = walkZone(index, 20, to);

    expect(reached).toBeGreaterThanOrEqual(goal);
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it.each([
    ['the great gate floor down into the galleries', 1, 2],
    ['the block hoist up onto the terraces', 2, 3],
  ])('carries the heroes on %s, nobody hurt on the way', (_, index, next) => {
    const { game, hp } = ride(index);

    expect(game.stage.zoneIndex).toBe(next);
    expect(game.player.hp).toBe(hp);
  });

  it.each([
    ['the fall', 1],
    ['the hoist', 2],
  ])('stands a hero who boarded %s running, never running on the spot', (_, index) => {
    const { game, zone } = clearedGame(index);
    openExit(game, zone);
    game.camera.x = zone.exit.fromCameraX;
    stand(game, game.player, zone.exit.x + zone.exit.width / 2);

    game.input.held.right = true;

    const states = new Set();
    for (let i = 0; i < zone.exit.brace + zone.exit.ride; i++) {
      tick(game);
      if (game.stage.exit?.phase === 'ride' && game.stage.exit.time > 1) {
        states.add(game.player.state);
      }
    }

    expect(states.has('run')).toBe(false);
    expect(states.has('walk')).toBe(false);
  });

  it('is never a flat walk: every zone climbs at least three heights', () => {
    for (const zone of mission.zones.slice(0, -1)) {
      const heights = new Set();
      for (let x = zone.left; x < zone.right; x += 8) {
        heights.add(groundAt(mission.terrain, x));
      }

      expect(heights.size, zone.label).toBeGreaterThanOrEqual(3);
    }
  });

  it('crosses the broken span on its piers, the plank bridge and a boat moored low on the water', () => {
    const moat = mission.zones[0];
    const span = mission.terrain.water.filter(
      (gap) => gap.from >= moat.left && gap.to <= moat.right,
    );

    expect(span.map((gap) => gap.to - gap.from).every((width) => width <= 56)).toBe(true);
    expect(groundOf(moat, 600)).toBe(groundOf(moat, 400));
    expect(platformUnder(mission.terrain, moat.left + 744, groundOf(moat, 400))?.kind).toBe(
      'bsPlankBridge',
    );
    expect(platformUnder(mission.terrain, moat.left + 828, groundOf(moat, 0) + 4)?.kind).toBe(
      'bsBoat',
    );
  });

  it('keeps a hollow under the far wall-walk, high enough to walk into', () => {
    const wall = mission.zones[1];
    const walk = platformUnder(mission.terrain, wall.left + 760, groundOf(wall, 700));

    expect(walk).not.toBeNull();
    expect(groundOf(wall, 760) - walk.y).toBeGreaterThanOrEqual(64);
  });

  it('ends in the court with the Ash King and the door on one flat line, nothing under its steps', () => {
    const court = mission.zones.at(-1);
    const doorGround = new Set();
    for (let x = mission.length - DOOR_RUN; x <= mission.length; x++) {
      doorGround.add(groundAt(mission.terrain, x));
    }

    expect(court.boss).toBe('pheh');
    expect(mission.boss).toBe('pheh');
    expect(doorGround.size).toBe(1);
    expect(mission.props.at(-1).kind).toBe(mission.endWall);
  });
});
