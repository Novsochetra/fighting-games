import { describe, expect, it } from 'vitest';
import { DRIFT_LOG } from '../../../src/data/lake-hazards.js';
import { vaultAcross } from '../../../src/sim/brains/enemy/vault.js';
import { airBoatUnder } from '../../../src/sim/hazards/air-boats.js';
import { launchDriftLog, updateDriftLogs } from '../../../src/sim/hazards/drift-logs.js';
import { BENG_MEALEA, clearedZone } from '../../support/beng-mealea-route.js';
import { raiderOn } from '../../support/lake-game.js';

const ferry = { kind: 'pdFerry', x: 100, y: 184, width: 112 };
const longboat = { kind: 'longboat', x: 300, y: 184, width: 168 };
const game = { boats: [longboat, ferry] };
const standing = (x) => ({ x, y: 184, airborne: false, state: 'idle' });

describe('a boat that takes a jump along', () => {
  it('is the rope ferry, for whoever stands on her deck', () => {
    expect(airBoatUnder(game, standing(150))).toBe(ferry);
  });

  it('is no other boat, and none for who stands ashore or is in the air already', () => {
    expect(airBoatUnder(game, standing(350))).toBeNull();
    expect(airBoatUnder(game, standing(60))).toBeNull();
    expect(airBoatUnder(game, { ...standing(150), airborne: true })).toBeNull();
  });

  it('is missing on a road without boats', () => {
    expect(airBoatUnder({}, standing(150))).toBeNull();
  });
});

const [STONES] = BENG_MEALEA.terrain.platforms.filter(({ kind }) => kind === 'bmLoneLength32');

function onTheRaft(kind, ahead) {
  const { game: crossing } = clearedZone('crossing');
  const raft = crossing.boats.find((boat) => boat.kind === 'bmRaft');
  raft.x = STONES.x - raft.width - 10;
  const raider = raiderOn(crossing, kind, { x: raft.x + raft.width - ahead, y: raft.y });
  Object.assign(raider, { state: 'walk', walkDirection: 1, facing: 1 });
  crossing.camera.x = raft.x - 100;

  return { crossing, raft, raider };
}

describe('a raider on a raft that takes along whoever is in the air over it', () => {
  it('is known to stand on it', () => {
    const { crossing, raft, raider } = onTheRaft('knife', 30);

    expect(airBoatUnder(crossing, raider)).toBe(raft);
    expect(airBoatUnder(crossing, { ...raider, x: raft.x - 20 })).toBeNull();
  });

  it('hops a balk straight up, as a hop against it would end past the prow', () => {
    const { crossing, raider } = onTheRaft('knife', 10);
    launchDriftLog(crossing);
    crossing.lakeRaid.logs[0].x = raider.x + DRIFT_LOG.halfWidth + 10;

    updateDriftLogs(crossing);

    expect(raider.airborne).toBe(true);
    expect(raider.vx).toBe(0);
  });

  it('never vaults off it onto what stands still', () => {
    const { crossing, raider } = onTheRaft('vaulter', 8);

    expect(vaultAcross(crossing, raider, STONES.x + 200)).toBe(false);
    expect(raider.airborne).toBe(false);
  });
});
