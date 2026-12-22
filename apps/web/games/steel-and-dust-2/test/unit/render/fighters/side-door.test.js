import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { clipAtFarJamb, sideDoorway, stepRise } from '../../../../src/render/fighters/side-door.js';

const TONLE_SAP = MISSIONS.findIndex((mission) => mission.theme === 'tonleSap');
const doorway = { left: 100, right: 112, rise: 9.5 };

function goingOut(phase, missionIndex = TONLE_SAP) {
  const player = { side: 'player' };

  return { game: { player, missionIndex, gateRun: { way: 'out', phase } }, player };
}

describe("a door seen from the side, on the hero's way in", () => {
  it("is the Tonle Sap's tower door while the hero runs up to its hole and steps in", () => {
    for (const phase of ['through', 'enter']) {
      const { game, player } = goingOut(phase);

      expect(sideDoorway(game, player)).toBe(MISSIONS[TONLE_SAP].wayOut.doorway);
    }
  });

  it('is none for anyone else, at any other step, on the way in, or at a door seen front-on', () => {
    const { game, player } = goingOut('enter');

    expect(sideDoorway(game, { side: 'enemy' })).toBeNull();
    expect(sideDoorway(goingOut('smash').game, player)).toBeNull();
    expect(sideDoorway({ ...game, gateRun: { way: 'in', phase: 'enter' } }, player)).toBeNull();
    expect(sideDoorway({ ...game, gateRun: null }, player)).toBeNull();

    const frontOn = goingOut(
      'enter',
      MISSIONS.findIndex((mission) => mission.wayOut?.doorway.dark),
    );
    expect(sideDoorway(frontOn.game, frontOn.player)).toBeNull();
  });

  it("lifts the hero up its sill's step over the last of the run, and no higher", () => {
    const runUpFrom = 50;

    expect(stepRise(doorway, { x: 50, runUpFrom })).toBe(0);
    expect(stepRise(doorway, { x: 96, runUpFrom })).toBeCloseTo(4.75);
    expect(stepRise(doorway, { x: 100, runUpFrom })).toBe(9.5);
    expect(stepRise(doorway, { x: 140, runUpFrom })).toBe(9.5);
  });

  it('climbs the step over a whole stride from where a lunge left the hero, close or past it', () => {
    expect(stepRise(doorway, { x: 96, runUpFrom: 96 })).toBe(0);
    expect(stepRise(doorway, { x: 100, runUpFrom: 96 })).toBeCloseTo(4.75);
    expect(stepRise(doorway, { x: 104, runUpFrom: 96 })).toBe(9.5);
    expect(stepRise(doorway, { x: 103, runUpFrom: 103 })).toBe(0);
    expect(stepRise(doorway, { x: 107, runUpFrom: 103 })).toBeCloseTo(4.75);
  });

  it('keeps the hero on the near side of the far jamb, and the wall on its far side', () => {
    const calls = [];
    const context = {
      beginPath: () => calls.push(['beginPath']),
      rect: (...args) => calls.push(['rect', ...args]),
      clip: () => calls.push(['clip']),
    };

    clipAtFarJamb(context, doorway, { heroSide: true });
    clipAtFarJamb(context, doorway, { heroSide: false });

    const [hero, wall] = calls.filter(([name]) => name === 'rect');
    expect(hero[1] + hero[3]).toBe(doorway.right);
    expect(wall[1]).toBe(doorway.right);
  });
});
