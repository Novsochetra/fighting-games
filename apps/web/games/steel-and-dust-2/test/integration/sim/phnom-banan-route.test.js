import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { openExit } from '../../../src/sim/stage/exits.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { floorAt } from '../../../src/sim/stage/ride.js';
import { floorBelow, groundAt, waterAt } from '../../../src/sim/stage/terrain.js';
import { tick } from '../../../src/sim/tick.js';
import { stand } from '../../support/ride-game.js';
import { createTestGame } from '../../support/test-game.js';

const mission = MISSIONS.find((one) => one.theme === 'phnomBanan');
const zoneIndex = (scene) => mission.zones.findIndex((zone) => zone.scene === scene);
const STONE_NEAR = 76;
const LOOK_AHEAD = 14;
const STEP_UP = 8;
const JUMP_UP = 32;
// the end door's picture covers about this much of the road's end, its steps among it
const DOOR_RUN = 120;
// the longest that raiders coming aboard hold a ride up
const ABOARD = 240;
// the longest walk is some thousands of ticks, slow on a busy computer
const PATIENCE = 30000;
const EXITS = mission.zones.filter((zone) => zone.exit).map((zone) => zone.scene);

function clearedGame(index) {
  const game = createTestGame();
  selectMission(game, mission.index);
  startPlay(game);
  game.gateRun = null;

  const zone = mission.zones[index];
  Object.assign(game.stage, {
    zoneIndex: index,
    waveIndex: zone.waves.length - 1,
    spawnQueue: [],
    roadFrom: zone.left - 400,
  });
  game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
  game.covers.forEach((cover) => Object.assign(cover, { hider: null }));

  return { game, zone };
}

// a stone on its way down to him, as near as he must jump to clear it
const stoneComing = ({ boulders }, hero) =>
  boulders.some(({ state, x }) => state === 'rolling' && x > hero.x && x - hero.x < STONE_NEAR);

// only a player's own inputs, so a gap the hero cannot cross fails the walk: he jumps where the
// floor ahead (a deck within a jump over him, or the road) rises or falls by more than a step
function walkRight(game, to, limit) {
  const hero = game.player;
  for (let i = 0; i < limit && hero.x < to; i++) {
    const ahead = floorBelow(game.terrain, hero.x + LOOK_AHEAD, hero.y - JUMP_UP);
    const blocked = Math.abs(hero.y - ahead) > STEP_UP;

    game.input.held.right = true;
    game.input.pressed.jump = (blocked || stoneComing(game, hero)) && !hero.airborne;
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
  Object.assign(game, { arena: null, camera: { ...game.camera, x: game.player.x - 160 } });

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
  const longest = zone.exit.brace + zone.exit.ride + ABOARD;
  for (let i = 0; i < longest && (i === 0 || game.stage.exit); i++) {
    game.input.held.right = true;
    tick(game);
    game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
    if (game.stage.exit?.phase === 'ride' && game.stage.exit.time > 1) {
      states.add(game.player.state);
    }
  }

  game.input.held.right = false;

  return { game, zone, hp, states };
}

describe('Phnom Banan', () => {
  it.each([
    ['the Riverbank, over the creek and the loading stage to the bridge head', 'river', -280, 1430],
    ['the Sangker Bridge, over the sagging span to the far bank', 'bridge', -280, 940],
    ['the Naga Stair, over the living roots and the drain to the last landing', 'stair', -30, 1330],
    ['the cliff path, before its planks come down, and the cave', 'shrine', -290, 1020],
    ['the Deep, over the raft and the hung deck to the hoist', 'deep', 24, 1060],
  ])(
    'is walked across %s with a walk and a jump, unhurt',
    (_, scene, from, to) => {
      const { game, reached, goal } = walkZone(scene, from, to);

      expect(reached).toBeGreaterThanOrEqual(goal);
      expect(game.player.hp).toBe(game.player.maxHp);
    },
    PATIENCE,
  );

  it.each(EXITS)('carries the heroes out of the %s, nobody hurt on the way', (scene) => {
    const { game, zone, hp, states } = ride(scene);

    expect(game.stage.zoneIndex).toBe(zoneIndex(scene) + 1);
    expect(game.player.hp).toBe(hp);
    // on a deck that is fought on he moves as on the road; on any other he stands
    expect(states.has('run') || states.has('walk')).toBe(Boolean(zone.exit.fights));
  });

  it.each(EXITS)('lands the ride out of the %s on level ground', (scene) => {
    const { exit } = mission.zones[zoneIndex(scene)];
    const landing = new Set();
    for (let x = exit.x + exit.shift; x < exit.x + exit.shift + exit.width; x++) {
      landing.add(floorAt(mission.terrain, x));
    }

    expect(landing.size).toBe(1);
  });

  it('is never a flat walk: every place climbs at least four heights', () => {
    for (const zone of mission.zones.filter(({ boss }) => !boss)) {
      const heights = new Set();
      for (let x = zone.left; x < zone.right; x += 8) {
        if (!waterAt(mission.terrain, x)) {
          heights.add(groundAt(mission.terrain, x));
        }
      }

      expect(heights.size, zone.label).toBeGreaterThanOrEqual(4);
    }
  });

  it('comes in and ends at its doors on level ground, nothing under their steps', () => {
    const { wall, steps } = mission.wayIn;
    const [entry, door] = [new Set(), new Set()];
    for (let x = 0; x <= Math.ceil(steps.foot); x++) {
      entry.add(groundAt(mission.terrain, x));
    }

    for (let x = mission.length - DOOR_RUN; x <= mission.length; x++) {
      door.add(groundAt(mission.terrain, x));
    }

    expect(wall.kind).toBe(mission.props[0].kind);
    expect(entry.size).toBe(1);
    expect(door.size).toBe(1);
    expect(mission.props.at(-1).kind).toBe(mission.endWall);
  });
});

describe('the cliff path of Phnom Banan', () => {
  const middleOf = ({ from, to }) => (from + to) / 2;
  const drops = mission.terrain.water.filter(({ onward }) => onward);

  it('comes down behind him, plank after plank', () => {
    const { game } = walkZone('shrine', -290, 40);
    for (let i = 0; i < 240; i++) {
      tick(game);
    }

    const shrine = mission.zones[zoneIndex('shrine')];
    const walk = game.fallingPlanks.filter(
      ({ x }) => x > shrine.left - 300 && x < shrine.left + 20,
    );

    expect(walk).toHaveLength(4);
    expect(walk.map(({ state }) => state)).toEqual(walk.map(() => 'gone'));
  });

  it("puts whoever falls out on the cave's side, as the way back is gone", () => {
    expect(drops).toHaveLength(2);
    for (const drop of drops) {
      const { game } = clearedGame(zoneIndex('shrine'));
      game.fallingPlanks = [];
      game.terrain.platforms = [];
      Object.assign(game.player, { x: middleOf(drop) - 30, y: 184, airborne: true, facing: -1 });
      Object.assign(game, { arena: null, camera: { ...game.camera, x: drop.from - 160 } });
      for (let i = 0; i < 400 && game.player.x < drop.to; i++) {
        tick(game);
      }

      expect(game.player.x).toBeGreaterThanOrEqual(drop.to);
      expect(game.player.state).not.toBe('ko');
    }
  });
});
