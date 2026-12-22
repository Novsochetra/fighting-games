import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { openExit } from '../../../src/sim/stage/exits.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { floorAt } from '../../../src/sim/stage/ride.js';
import { floorBelow, groundAt, waterAt } from '../../../src/sim/stage/terrain.js';
import { tick } from '../../../src/sim/tick.js';
import { stand } from '../../support/ride-game.js';
import { createTestGame } from '../../support/test-game.js';

const mission = MISSIONS.find((one) => one.theme === 'phnomDa');
const zoneIndex = (scene) => mission.zones.findIndex((zone) => zone.scene === scene);
const LOOK_AHEAD = 14;
const STEP_UP = 8;
const JUMP_UP = 32;
// the end door's picture covers about this much of the road's end, its steps among it
const DOOR_RUN = 120;
// the longest that raiders coming aboard hold a ride up
const ABOARD = 240;
const EXITS = mission.zones.filter((zone) => zone.exit).map((zone) => zone.scene);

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

function walkZone(scene, from, to) {
  const { game, zone } = clearedGame(zoneIndex(scene));
  stand(game, game.player, zone.left + from);
  Object.assign(game, { arena: null, camera: { ...game.camera, x: zone.left } });

  return { game, reached: walkRight(game, zone.left + to, 6000), goal: zone.left + to };
}

// boards the zone's ride and stays on it to its end; whoever comes aboard is knocked off at once
function ride(scene) {
  const { game, zone } = clearedGame(zoneIndex(scene));
  openExit(game, zone);
  game.camera.x = zone.exit.fromCameraX;
  stand(game, game.player, zone.exit.x + zone.exit.width / 2);

  const { hp } = game.player;
  const states = new Set();
  game.input.held.right = true;
  const longest = zone.exit.brace + zone.exit.ride + ABOARD;
  for (let i = 0; i < longest && (i === 0 || game.stage.exit); i++) {
    tick(game);
    game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
    if (game.stage.exit?.phase === 'ride' && game.stage.exit.time > 1) {
      states.add(game.player.state);
    }
  }

  game.input.held.right = false;

  return { game, zone, hp, states };
}

describe('Phnom Da', () => {
  it.each([
    ['the Drowned Fields, over the breach and the sluice to the levee', 'fields', 1120],
    ['the Stilt Village, over the gap and down the flooded yard to the bridge', 'village', 1140],
    ['the Laterite Cut, over the gully and down into the pit', 'cut', 1040],
    ['the Cave, over the sump and through the squeeze to the hoist', 'cave', 1000],
    ['the Brick Terraces, over the collapse to the scaffold', 'terraces', 1100],
  ])('is walked across %s with a walk and a jump, unhurt', (_, scene, to) => {
    const { game, reached, goal } = walkZone(scene, 24, to);

    expect(reached).toBeGreaterThanOrEqual(goal);
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it.each(EXITS)('carries the heroes out of the %s, nobody hurt on the way', (scene) => {
    const { game, zone, hp, states } = ride(scene);

    expect(game.stage.zoneIndex).toBe(zoneIndex(scene) + 1);
    expect(game.player.hp).toBe(hp);
    // on a deck that is fought on he moves as on the road; on any other he stands
    expect(states.has('run') || states.has('walk')).toBe(Boolean(zone.exit.fights));
  });

  it.each(EXITS)('lands the ride out of the %s on level ground, or a level deck', (scene) => {
    const { exit } = mission.zones[zoneIndex(scene)];
    const landing = new Set();
    for (let x = exit.x + exit.shift; x < exit.x + exit.shift + exit.width; x++) {
      landing.add(floorAt(mission.terrain, x));
    }

    expect(landing.size).toBe(1);
  });

  it('is never a flat walk: every zone but the lake climbs at least three heights', () => {
    for (const zone of mission.zones.filter(({ boss, lake }) => !boss && !lake)) {
      const heights = new Set();
      for (let x = zone.left; x < zone.right; x += 8) {
        if (!waterAt(mission.terrain, x)) {
          heights.add(groundAt(mission.terrain, x));
        }
      }

      expect(heights.size, zone.label).toBeGreaterThanOrEqual(3);
    }
  });

  it('comes in at its door on level ground, and climbs a stair that is walked to the porch of the last', () => {
    const { wall, steps } = mission.wayIn;
    const entry = new Set();
    for (let x = 0; x <= Math.ceil(steps.foot); x++) {
      entry.add(groundAt(mission.terrain, x));
    }

    const door = mission.props.at(-1);
    const stair = Array.from({ length: DOOR_RUN }, (_, i) =>
      groundAt(mission.terrain, mission.length - DOOR_RUN + i),
    );

    expect(wall.kind).toBe(mission.props[0].kind);
    expect(entry.size).toBe(1);
    expect(door.kind).toBe(mission.endWall);
    expect(Math.min(...stair)).toBe(door.y);
    expect(stair.every((y, i) => i === 0 || Math.abs(y - stair[i - 1]) <= STEP_UP)).toBe(true);
  });
});
