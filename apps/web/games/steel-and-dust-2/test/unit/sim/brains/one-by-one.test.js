import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../../src/config.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { planClimb } from '../../../../src/sim/brains/enemy/climb.js';
import { landingSpot } from '../../../../src/sim/brains/enemy/landing-spot.js';
import { standsInLine } from '../../../../src/sim/brains/enemy/one-by-one.js';
import { createFighter } from '../../../../src/sim/fighters/create-fighter.js';
import { buildTerrain, useTerrain } from '../../../support/terrain-game.js';
import { createPlayingGame } from '../../../support/test-game.js';

// a bank 30px up from x 400 on
const BANK = buildTerrain({
  ground: [
    [400, 0],
    [400, 30],
    [600, 30],
  ],
});
const BANK_TOP = GROUND_Y - 30;
const APART = MISSIONS.findIndex((mission) => mission.raidersApart);

function raiderAt(kind, x, y, fields = {}) {
  return Object.assign(createFighter('enemy', kind, x, y), { state: 'walk', ...fields });
}

function atTheFoot(kind, x, onTop) {
  const game = useTerrain(createPlayingGame(), BANK);
  const climber = raiderAt(kind, x, GROUND_Y);
  Object.assign(game, { missionIndex: APART, fighters: [game.player, ...onTop, climber] });
  Object.assign(game.player, { x: 480, y: BANK_TOP });

  return { game, climber };
}

function waitsBelow(...onTop) {
  const { game, climber } = atTheFoot('shield', 390, onTop);

  return standsInLine(game, climber, planClimb);
}

function spotOver(...onTop) {
  const { game, climber } = atTheFoot('grunt', 392, onTop);

  return landingSpot(game, climber, { toX: 408, rise: 30 });
}

describe('a raider at the foot of a step', () => {
  it('goes up when nobody stands where he would come down', () => {
    expect(waitsBelow()).toBe(false);
    expect(waitsBelow(raiderAt('grunt', 500, BANK_TOP, { state: 'idle' }))).toBe(false);
  });

  it('never comes down on the head of a man who stands up there', () => {
    expect(waitsBelow(raiderAt('shield', 412, BANK_TOP, { state: 'attack' }))).toBe(true);
  });

  it('comes down beyond him where there is room, and waits while there is none', () => {
    const [near, far] = [raiderAt('grunt', 402, BANK_TOP), raiderAt('grunt', 446, BANK_TOP)];

    expect(spotOver(near)).toBeGreaterThan(430);
    expect(spotOver(near, far)).toBeNull();
  });

  it('counts one in the air where he will come down', () => {
    const inTheAir = raiderAt('grunt', 394, BANK_TOP, { airborne: true });
    Object.assign(inTheAir.ai, { hopWait: 40, landsAt: 452 });

    expect(spotOver(inTheAir)).toBe(408);
  });

  it('is not kept by one who stands beside him at the foot', () => {
    expect(waitsBelow(raiderAt('grunt', 408, GROUND_Y + 40, { state: 'idle' }))).toBe(false);
  });
});
