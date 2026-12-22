import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { launchRaiderBoat } from '../../../src/sim/hazards/raider-boat-launch.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { tick } from '../../../src/sim/tick.js';
import { createTestGame } from '../../support/test-game.js';

const mission = MISSIONS.find((one) => one.theme === 'phnomDa');
const indexOf = (scene) => mission.zones.findIndex((zone) => zone.scene === scene);
const CANAL = mission.zones[indexOf('canal')];
const CUT = mission.zones[indexOf('cut')];
const lake = mission.terrain.water.find((span) => span.lake);

function gameAt(zone, place) {
  const game = createTestGame();
  selectMission(game, mission.index);
  startPlay(game);
  game.gateRun = null;
  Object.assign(game.stage, { zoneIndex: mission.zones.indexOf(zone), waveIndex: -1 });
  Object.assign(game.player, place, { airborne: false, state: 'idle' });
  game.camera.x = place.x - 160;

  return game;
}

function alone(game, ticks, right) {
  for (let i = 0; i < ticks; i++) {
    game.fighters = [game.player];
    game.stage.spawnQueue = [];
    game.lakeRaid.logs = [];
    game.input.held.right = right;
    tick(game);
  }
}

const ferryGame = () => gameAt(CANAL, { x: lake.from + 20, y: 184 });
const ferryOf = (game) => game.boats.find((boat) => !boat.raiders);

describe('the rope ferry over the old canal', () => {
  it('carries the hero from the levee to the village in 14 to 17 seconds, and stops there', () => {
    const game = ferryGame();
    const ferry = ferryOf(game);
    let ticks = 0;
    while (ferry.x < ferry.mooring && ticks < 2000) {
      alone(game, 1, false);
      ticks++;
    }

    expect(ticks / 60).toBeGreaterThan(14);
    expect(ticks / 60).toBeLessThan(17);
    expect(ferry.x + ferry.width).toBe(lake.to);
    expect(game.player.x).toBeGreaterThan(ferry.x);
    expect(game.player.y).toBe(ferry.y);
  });

  it('lets raiders at it from both ends out on the water', () => {
    const game = ferryGame();
    alone(game, 400, false);
    launchRaiderBoat(game, { kind: 'knife', side: -1 });
    launchRaiderBoat(game, { kind: 'knife', side: 1 });

    expect(game.boats.filter((boat) => boat.raiders).map((boat) => boat.kind)).toEqual([
      'pdPunt',
      'pdLongboat',
    ]);
  });
});

describe('the rope bridge to the hill', () => {
  const [{ from, to }] = mission.terrain.water.filter((span) => span.onward);
  const bridgeGame = (x) => gameAt(CUT, { x, y: groundAt(mission.terrain, from - 4) });

  it('is level with both its banks, and holds whoever walks on over', () => {
    const game = bridgeGame(from - 30);
    const { hp } = game.player;
    alone(game, 150, true);

    expect(game.fallingPlanks.map((plank) => plank.y)).toEqual(
      Array(4).fill(groundAt(mission.terrain, to + 4)),
    );
    expect(game.player.x).toBeGreaterThan(to);
    expect(game.player.hp).toBe(hp);
  });

  it('comes down whole behind him', () => {
    const game = bridgeGame(from - 30);
    alone(game, 150, true);
    alone(game, 200, false);

    expect(game.fallingPlanks.every((plank) => plank.state === 'gone')).toBe(true);
  });

  it('puts whoever stands still on it and falls out on the hill, never back where it began', () => {
    const game = bridgeGame(from + 20);
    alone(game, 140, false);

    expect(game.player.x).toBeGreaterThan(to);
    expect(game.player.y).toBe(groundAt(mission.terrain, game.player.x));
  });
});
