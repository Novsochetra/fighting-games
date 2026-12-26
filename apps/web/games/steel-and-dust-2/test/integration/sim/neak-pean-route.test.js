import { describe, expect, it } from 'vitest';
import { openExit } from '../../../src/sim/stage/exits.js';
import { SACK, SACK_REACH } from '../../../src/sim/stage/ride-sack.js';
import { floorAt } from '../../../src/sim/stage/ride.js';
import { groundAt, waterAt } from '../../../src/sim/stage/terrain.js';
import { tick } from '../../../src/sim/tick.js';
import { stand } from '../../support/ride-game.js';
import { clearedZone, indexOf, jumpIsDue, mission } from '../../support/river-crew.js';

// the end door's picture covers about this much of the road's end, its steps among it
const DOOR_RUN = 120;
// the longest that raiders coming aboard hold a ride up
const ABOARD = 240;
const EXITS = mission.zones.filter((zone) => zone.exit).map((zone) => zone.scene);

// only a player's own inputs, so a gap the hero cannot cross fails the walk
function walkRight(game, to, limit) {
  const hero = game.player;
  for (let i = 0; i < limit && hero.x < to; i++) {
    game.input.held.right = true;
    game.input.pressed.jump = jumpIsDue(game);
    game.input.held.jump = game.input.pressed.jump;
    game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
    game.stage.spawnQueue = [];

    tick(game);
  }

  game.input.held.right = false;

  return hero.x;
}

function walkZone(scene, from, to) {
  const { game, zone } = clearedZone(indexOf(scene));
  stand(game, game.player, zone.left + from);
  Object.assign(game, { arena: null, camera: { ...game.camera, x: zone.left } });

  return { game, reached: walkRight(game, zone.left + to, 6000), goal: zone.left + to };
}

// a sack is told by its shadow before it lands: as a player would, the hero steps off the marked spot
// toward the far end of the deck and waits
function rideOn({ input, player, stage }) {
  const { sack, carrier } = stage.exit ?? {};
  const marked = sack?.time !== undefined && sack.time < SACK.warn + SACK.fall;
  const under = marked && Math.abs(sack.x - player.x) <= SACK_REACH * 3;
  const left = under && sack.x > carrier.x + carrier.width / 2;

  input.held.left = left;
  input.held.right = !left && (!marked || under);
}

function ride(scene) {
  const { game, zone } = clearedZone(indexOf(scene));
  openExit(game, zone);
  game.camera.x = zone.exit.fromCameraX;
  stand(game, game.player, zone.exit.x + zone.exit.width / 2);

  const { hp } = game.player;
  const states = new Set();
  const longest = zone.exit.brace + zone.exit.ride + ABOARD;
  for (let i = 0; i < longest && (i === 0 || game.stage.exit); i++) {
    rideOn(game);
    tick(game);
    game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
    if (game.stage.exit?.phase === 'ride' && game.stage.exit.time > 1) {
      states.add(game.player.state);
    }
  }

  Object.assign(game.input.held, { left: false, right: false });

  return { game, zone, hp, states };
}

describe('Neak Pean', () => {
  it.each([
    ["Baray's Edge, over the dyke and the sluice down to the landing", 'edge', 1120],
    ['the Drowned Causeway, over the pillars and the boardwalk to the shore', 'causeway', 1140],
    ['the Four Pools, over the stage, the emptied pool and the pedestals', 'pools', 1040],
    ['the Conduit, over the lintel and through the root hall to the well', 'conduit', 1020],
  ])('is walked across %s with a walk and a jump, unhurt', (_, scene, to) => {
    const { game, reached, goal } = walkZone(scene, 24, to);

    expect(reached).toBeGreaterThanOrEqual(goal);
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it.each(EXITS)('carries the heroes out of the %s, nobody hurt on the way', (scene) => {
    const { game, zone, hp, states } = ride(scene);

    expect(game.stage.zoneIndex).toBe(indexOf(scene) + 1);
    expect(game.player.hp).toBe(hp);
    // on a deck that is fought on he moves as on the road; on any other he stands
    expect(states.has('run') || states.has('walk')).toBe(Boolean(zone.exit.fights));
  });

  it.each(EXITS)('lands the ride out of the %s on level ground, or a level deck', (scene) => {
    const { exit } = mission.zones[indexOf(scene)];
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
