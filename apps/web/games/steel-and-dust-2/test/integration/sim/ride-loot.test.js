import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { openExit } from '../../../src/sim/stage/exits.js';
import { floorBelow, groundAt } from '../../../src/sim/stage/terrain.js';
import { piece } from '../../support/loot-game.js';
import { stand } from '../../support/ride-game.js';
import { createRecordedRenderer } from '../../support/recorded-view.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const rides = MISSIONS.flatMap((mission, missionIndex) =>
  mission.zones.flatMap((zone, zoneIndex) => (zone.exit ? [{ missionIndex, zoneIndex }] : [])),
);
const nameOf = ({ missionIndex, zoneIndex }) => {
  const { theme, zones } = MISSIONS[missionIndex];

  return `${theme}: ${zones[zoneIndex].exit.art ?? zones[zoneIndex].exit.kind}`;
};

const ROAD = rides.map((ride) => [nameOf(ride), ride]);
// the recorded canvas holds no pixels, which a lamp's light on the stone is made from
const lampLit = ({ missionIndex, zoneIndex }) =>
  MISSIONS[missionIndex].zones
    .slice(zoneIndex, zoneIndex + 2)
    .some(({ lights = [] }) => lights.some(({ kind }) => kind === 'lamp'));
const DRAWN = ROAD.filter(
  ([name, ride]) => /^(samborPreiKuk|taProhm):/.test(name) && !lampLit(ride),
);

// the zone cleared with loot about, the hero on its exit and the ride `share` of the way there
function riding({ missionIndex, zoneIndex }, { loot = [], chests = [], share = 0 } = {}) {
  const game = createTestGame();
  selectMission(game, missionIndex);
  startPlay(game);
  game.gateRun = null;

  const zone = MISSIONS[missionIndex].zones[zoneIndex];
  const { exit } = zone;
  Object.assign(game.stage, { zoneIndex, waveIndex: zone.waves.length - 1, spawnQueue: [] });
  game.fighters = [game.player];
  openExit(game, zone);
  game.camera.x = exit.fromCameraX;
  stand(game, game.player, exit.x + exit.width / 2);
  Object.assign(game, { loot: loot.map((make) => make(exit, game)), chests });
  runTicks(game, 1 + Math.round(exit.ride * share));

  return { game, exit };
}

// raiders who come aboard hold a ride that fights until they are beaten
function rideOut(game, exit) {
  for (let tick = 0; tick < exit.ride * 2 && game.stage.exit; tick++) {
    runTicks(game, 1);
    game.fighters = game.fighters.filter(({ side }) => side === 'player');
  }
}

// on the screen the ride leaves, clear of what the heroes stand on
const beside = ({ x, fromCameraX }) => (x - fromCameraX > 60 ? x - 30 : x + 200);
const coin = (changes) => (exit, game) =>
  piece({ x: beside(exit), y: groundAt(game.terrain, beside(exit)) - 60, ...changes });

describe.each(ROAD)('loot on the ride %s', (_, ride) => {
  it('that hung in the air as it set off comes down where it was, and stays behind', () => {
    const { game, exit } = riding(ride, { loot: [coin()], share: 0.2 });
    const [left] = game.loot;
    const floor = floorBelow(game.terrain, left.x, groundAt(game.terrain, beside(exit)) - 60);

    expect(game.stage.exit.phase).toBe('ride');
    expect(left.y).toBeGreaterThan(floor - 20);
    expect(Math.abs(left.x - beside(exit))).toBeLessThan(12);

    left.time = 0;
    rideOut(game, exit);

    expect(game.stage.exit).toBeNull();
    expect(game.loot).not.toContain(left);
    expect(left.taken).toBe(false);
    // a ride with gifts of its own lands with fresh coins lying about
    if (!exit.gifts) {
      expect(game.loot).toEqual([]);
      expect(game.coins).toBe(0);
    }
  });

  it('that lies on what the heroes ride goes to them', () => {
    const aboard = (exit, game) => {
      const x = exit.x + exit.width - 4;

      return piece({ x, y: groundAt(game.terrain, x), landed: true, time: 60 });
    };
    const { game } = riding(ride, { loot: [aboard] });

    expect(game.stage.exit.phase).toBe('ride');
    expect(game.loot).toEqual([]);
    expect(game.coins).toBe(1);
  });
});

describe.each(DRAWN)('loot as the ride %s shows it', (_, ride) => {
  const callsWith = (options) => createRecordedRenderer()(riding(ride, options).game).calls;
  const resting = coin({ landed: true, time: 60 });

  it('goes with the screen it lies on, and out of sight with it', () => {
    const early = { share: 0.05 };
    const late = { share: 0.9 };

    expect(callsWith({ ...early, loot: [resting] })).toBeGreaterThan(callsWith(early));
    expect(callsWith({ ...late, loot: [resting] })).toBe(callsWith(late));
  });
});
