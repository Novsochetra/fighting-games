import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { openExit } from '../../../src/sim/stage/exits.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { floorAt } from '../../../src/sim/stage/ride.js';
import { floorBelow, groundAt, waterAt } from '../../../src/sim/stage/terrain.js';
import { tick } from '../../../src/sim/tick.js';
import { stand } from '../../support/ride-game.js';
import { createTestGame } from '../../support/test-game.js';

const mission = MISSIONS.find((one) => one.theme === 'banteayChhmar');
const zoneIndex = (scene) => mission.zones.findIndex((zone) => zone.scene === scene);
const LOOK_AHEAD = 14;
const STEP_UP = 8;
const JUMP_UP = 32;
// the end door's steps lie within this much of the road's end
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

// whoever comes aboard is knocked off at once
function ride(scene) {
  const { game, zone } = clearedGame(zoneIndex(scene));
  openExit(game, zone);
  game.camera.x = zone.exit.fromCameraX;
  stand(game, game.player, zone.exit.x + zone.exit.width / 2);

  const { hp } = game.player;
  const longest = zone.exit.brace + zone.exit.ride + ABOARD;
  for (let i = 0; i < longest && (i === 0 || game.stage.exit); i++) {
    tick(game);
    game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
  }

  return { game, hp };
}

describe('the road through Banteay Chhmar', () => {
  it.each([
    ['the Dry Baray, over the bank, the bed, the village and the ford', 'baray', 1140],
    ['the Long Causeway, over its two breaks and down to the quay', 'causeway', 1140],
    ['the Carved Gallery, up the fallen vault to the top of the wall', 'gallery', 1400],
    ['the Numbering Yard, over the stacks and the wash pit to the wheel hoist', 'yard', 1040],
    ['the Fallen Heart, past the fig and over the shields', 'heart', 1140],
  ])('is walked across %s with a walk and a jump, unhurt', (_, scene, to) => {
    const { game, reached, goal } = walkZone(scene, 24, to);

    expect(reached).toBeGreaterThanOrEqual(goal);
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it.each(EXITS)('carries the heroes out of the %s, nobody hurt on the way', (scene) => {
    const { game, hp } = ride(scene);

    expect(game.stage.zoneIndex).toBe(zoneIndex(scene) + 1);
    expect(game.player.hp).toBe(hp);
  });

  it.each(EXITS)('lands the ride out of the %s on level ground, or a level deck', (scene) => {
    const { exit } = mission.zones[zoneIndex(scene)];
    const landing = new Set();
    for (let x = exit.x + exit.shift; x < exit.x + exit.shift + exit.width; x++) {
      landing.add(floorAt(mission.terrain, x));
    }

    expect(landing.size).toBe(1);
  });

  it('is never a flat walk: every zone but the lake climbs at least five heights', () => {
    for (const zone of mission.zones.filter(({ boss, lake }) => !boss && !lake)) {
      const heights = new Set();
      for (let x = zone.left; x < zone.right; x += 8) {
        if (!waterAt(mission.terrain, x)) {
          heights.add(groundAt(mission.terrain, x));
        }
      }

      expect(heights.size, zone.label).toBeGreaterThanOrEqual(5);
    }
  });

  it('comes in and ends at its doors on level ground, nothing under their steps', () => {
    const { wall, steps } = mission.wayIn;
    const entry = new Set();
    for (let x = 0; x <= Math.ceil(steps.foot); x++) {
      entry.add(groundAt(mission.terrain, x));
    }

    const door = new Set();
    for (let x = mission.length - DOOR_RUN; x <= mission.length; x++) {
      door.add(groundAt(mission.terrain, x));
    }

    expect(wall.kind).toBe(mission.props[0].kind);
    expect(entry.size).toBe(1);
    expect(door.size).toBe(1);
    expect(mission.props.at(-1).kind).toBe(mission.endWall);
  });
});
