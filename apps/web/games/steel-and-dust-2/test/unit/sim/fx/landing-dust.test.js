import { describe, expect, it } from 'vitest';
import { SAND_FEET, STONE_FEET } from '../../../../src/data/foot-dust.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { fallingDust, heelDust, landingDust } from '../../../../src/sim/fx/landing-dust.js';
import { createLootGame } from '../../../support/loot-game.js';

const OWN = MISSIONS.findIndex((mission) => mission.footDust);
const zoneOf = (label) => MISSIONS[OWN].zones.findIndex((zone) => zone.label === label);

function onRoad(missionIndex, zoneIndex = 0) {
  const { game } = createLootGame();
  Object.assign(game, { missionIndex });
  Object.assign(game.stage, { zoneIndex });

  return game;
}

const SPOT = { x: 320.4, floor: 200 };
const kinds = ({ particles }) => particles.map(({ kind }) => kind);

describe('the dust under a landing', () => {
  it('is the puff of a road that has one, and a few specks on any other', () => {
    const [own, old] = [onRoad(OWN), onRoad(0)];
    [own, old].forEach((game) => landingDust(game, SPOT));

    expect(own.summons.at(-1)).toMatchObject({ sprite: SAND_FEET.lands, x: 320, y: 200 });
    expect(kinds(old)).toEqual(['dust', 'dust', 'dust']);
  });

  // Bug: the galleries' own grey puff was in their spec and got lost on its way to the zone, so sand flew from stone.
  it("is grey on the galleries' stone", () => {
    const game = onRoad(OWN, zoneOf('The Fallen Galleries'));
    landingDust(game, SPOT);

    expect(game.summons.at(-1).sprite).toBe(STONE_FEET.lands);
  });
});

describe('a body thrown down', () => {
  it('raises a wide low puff, and the leaves that lie there', () => {
    const { left, litter } = MISSIONS[OWN].zones[0];
    const at = (x) => {
      const game = onRoad(OWN);
      fallingDust(game, { x, floor: 184, count: 8 });

      return game;
    };
    const [among, beside] = [at(left + litter[0][0] + 20), at(left + litter[0][1] + 20)];

    expect(among.summons.at(-1).sprite).toBe(SAND_FEET.falls);
    expect(kinds(among).filter((kind) => kind === 'leaf').length).toBeGreaterThanOrEqual(5);
    expect(kinds(beside)).not.toContain('leaf');
  });

  it('throws as many specks as ever on a road without', () => {
    const game = onRoad(0);
    fallingDust(game, { ...SPOT, count: 8 });

    expect(game.particles).toHaveLength(8);
  });
});

describe('the heel of one who sets off', () => {
  const heel = (missionIndex, rest) => {
    const game = onRoad(missionIndex);
    heelDust(game, { x: 300, y: 184, way: 1, count: 2, back: 6, ...rest });

    return game;
  };

  it('raises a puff behind it, drawn for the way he goes', () => {
    expect(heel(OWN).summons.at(-1)).toMatchObject({ sprite: SAND_FEET.runs, x: 294 });
    expect(heel(OWN, { way: -1 }).summons.at(-1)).toMatchObject({
      sprite: 'pkHeelPuffLeft',
      x: 306,
    });
  });

  it('raises no more than specks once he runs, and on an older road', () => {
    for (const game of [heel(OWN, { ran: 400 }), heel(0)]) {
      expect(game.summons).toHaveLength(0);
      expect(kinds(game)).toEqual(['dust', 'dust']);
    }
  });
});
