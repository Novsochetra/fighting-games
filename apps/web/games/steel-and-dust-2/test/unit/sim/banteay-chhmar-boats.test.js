import { describe, expect, it } from 'vitest';
import { BOAT_DECK_Y, BOAT_KINDS } from '../../../src/data/boats.js';
import { CROSSING } from '../../../src/data/boats-banteay-chhmar.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { takeNiche, withNiches } from '../../../src/sim/hazards/boat-niches.js';
import { sinkRaiderBoat } from '../../../src/sim/hazards/boat-wreck.js';
import { paceOf } from '../../../src/sim/hazards/boat-motion.js';
import { createBoats } from '../../../src/sim/hazards/boats.js';
import {
  countCastOffWait,
  mayCastOff,
  roadReached,
  stillCrossing,
} from '../../../src/sim/hazards/crossing.js';
import { updateWarBoat } from '../../../src/sim/hazards/war-boat.js';
import { createTestGame } from '../../support/test-game.js';

const mission = MISSIONS.find((one) => one.theme === 'banteayChhmar');
const lake = mission.terrain.water.find((span) => span.lake);
const [warBoat] = createBoats(mission.boats);

function road({ stage, x = warBoat.quay, y = BOAT_DECK_Y, zoneIndex = 2, waited = 0 }) {
  const boat = { ...warBoat, x: warBoat.quay, roofs: [], zone: 2, stage, waited };
  const player = { x, y, airborne: false, state: 'idle' };

  return { boat, game: { boats: [boat], player, stage: { zoneIndex } } };
}

describe("the war boat over Banteay Chhmar's moat", () => {
  it('has a deck wide enough to fight on and a canopy that is a second deck', () => {
    const { width, roofs } = BOAT_KINDS.bcWarBoat;

    expect(width).toBeGreaterThanOrEqual(176);
    expect(roofs).toHaveLength(1);
    expect(roofs[0][0] + roofs[0][1]).toBeLessThan(width);
  });

  it('starts out on the moat, unseen, and moors at its far end', () => {
    expect(warBoat).toMatchObject({ stage: 'waiting', absent: true, quay: lake.from });
    expect(warBoat.x).toBe(lake.from + CROSSING.comeFrom);
    expect(warBoat.mooring + warBoat.width).toBe(lake.to);
    expect(warBoat.roofs[0].x - warBoat.x).toBe(BOAT_KINDS.bcWarBoat.roofs[0][0]);
  });

  it('leaves every other boat as it was', () => {
    const [ferry] = createBoats([{ kind: 'longboat', x: 10, y: BOAT_DECK_Y, width: 168 }]);

    expect(ferry).toMatchObject({ x: 10, sailing: false });
    expect(ferry.stage).toBeUndefined();
  });

  it('casts off with a hero aboard only once moored, after a wait for the other', () => {
    const { game, boat } = road({ stage: 'coming', x: warBoat.quay + 90 });
    expect(mayCastOff(game, [boat])).toBe(false);

    boat.stage = 'moored';
    expect(mayCastOff(game, [boat])).toBe(true);

    game.partner = { x: warBoat.quay - 30, y: BOAT_DECK_Y, state: 'idle' };
    expect(mayCastOff(game, [boat])).toBe(false);

    boat.waited = CROSSING.grace;
    countCastOffWait([boat]);
    expect(mayCastOff(game, [boat])).toBe(true);
  });

  it('holds its zone until it is a carving again', () => {
    expect(stillCrossing(road({ stage: 'arrived' }).game)).toBe(true);
    expect(stillCrossing(road({ stage: 'turning' }).game)).toBe(true);
    expect(stillCrossing(road({ stage: 'carved' }).game)).toBe(false);
    expect(stillCrossing(road({ stage: 'arrived', zoneIndex: 3 }).game)).toBe(false);
    expect(stillCrossing({ boats: [], stage: { zoneIndex: 2 } })).toBe(false);
  });

  it('is rowed the rest of the way faster once its last fight is won', () => {
    const { game, boat } = road({ stage: 'crossing' });
    const { waves } = mission.zones[2];
    const paceAt = (waveIndex) => {
      Object.assign(game.stage, { waveIndex, spawnQueue: [] });
      updateWarBoat(game);

      return paceOf(game, boat);
    };
    boat.phase = 0;
    Object.assign(game, {
      ...createTestGame(),
      ...game,
      missionIndex: mission.index,
      tickCount: 0,
    });

    expect(paceAt(0)).toBe(BOAT_KINDS.bcWarBoat.speed);
    expect(paceAt(waves.length - 1)).toBe(CROSSING.homeSpeed);
  });

  it('calls its waves by how far the boat has come, not by where on it a hero stands', () => {
    const { game } = road({ stage: 'crossing', x: warBoat.quay + 180 });
    expect(roadReached(game)).toBe(warBoat.quay + warBoat.width / 2);

    expect(roadReached(road({ stage: 'coming' }).game)).toBe(-Infinity);
    expect(roadReached(road({ stage: 'carved', x: 5000 }).game)).toBe(5000);
  });
});

describe('the boats that come at it', () => {
  it('give each stone soldier a niche of his own that goes where the boat goes', () => {
    const boat = withNiches({ kind: 'bcSoldierBoat', x: 300, y: 156, side: 1, raiders: [] });
    boat.raiders.push({ kind: 'stonespear' });
    takeNiche(boat, boat.raiders[0]);

    expect(boat.homes).toHaveLength(BOAT_KINDS.bcSoldierBoat.crew);
    expect(boat.raiders[0].home).toBe(boat.homes[0]);
    expect(boat.homes[0]).toMatchObject({ state: 'empty', y: 156 + 17 });
    expect(boat.homes[0].x).toBeGreaterThan(boat.homes[1].x);
  });

  it('are stone or timber: no blow sinks the stone ones', () => {
    for (const kind of ['bcWarBoat', 'bcSoldierBoat']) {
      const boat = { kind, x: 0, y: 156, width: 96, raiders: [], state: 'docked' };
      sinkRaiderBoat({}, boat);

      expect(boat.state).toBe('docked');
    }
  });

  it("have the raiders' raft drift off and their skiff founder by the stern", () => {
    expect(BOAT_KINDS.bcRaft.poled).toBeUndefined();
    expect(BOAT_KINDS.bcSkiff.poled).toBe(true);
    expect(BOAT_KINDS.bcSkiffDown.frames).toBeGreaterThan(1);
    expect(BOAT_KINDS.bcRaftWreck).toBeDefined();
  });
});
