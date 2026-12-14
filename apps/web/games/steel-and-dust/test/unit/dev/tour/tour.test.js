import { describe, expect, it } from 'vitest';

import {
  createTour,
  describe as describeTour,
  restartTour,
  tourFrame,
} from '../../../../dev/tour/src/tour.js';
import { missionAt } from '../../../../src/data/missions/index.js';
import { startPlay } from '../../../../src/sim/stage/flow.js';
import { createScenarioGame } from '../../../support/game-driver.js';

const MISSION = 12;

function playing() {
  const game = createScenarioGame('moss', MISSION);
  startPlay(game);
  game.fighters = game.fighters.filter((fighter) => fighter.side !== 'enemy');

  return game;
}

function touring(game) {
  const tour = createTour();
  restartTour(tour, game.missionIndex);

  return tour;
}

describe('a tour frame', () => {
  it('stops once when the game moves on to the next mission', () => {
    const game = playing();
    const tour = touring(game);
    game.missionIndex = MISSION + 1;

    expect(tourFrame(tour, game)).toBe(true);
    expect(tour.ended).toBe(true);
    expect(tourFrame(tour, game)).toBe(false);
  });

  it('leaves the hero alone with the autopilot off', () => {
    const game = playing();
    const tour = touring(game);
    tour.autopilot = false;

    expect(tourFrame(tour, game)).toBe(false);
    expect(game.input.held.right).toBeFalsy();
  });

  it('marks the tour over on the clear screen', () => {
    const game = playing();
    const tour = touring(game);
    game.mode = 'clear';

    expect(tourFrame(tour, game)).toBe(false);
    expect(tour.ended).toBe(true);
  });

  it('records the spot where the autopilot had to step the hero on', () => {
    const game = playing();
    const tour = touring(game);
    Object.assign(tour.memory, { bestX: game.player.x, still: 400 });
    const from = Math.round(game.player.x);

    tourFrame(tour, game);

    expect(tour.stuck).toEqual([
      { x: from, zone: missionAt(MISSION).zones[0].label, mission: MISSION },
    ]);
  });
});

describe('the tour status', () => {
  it('asks for a mission before the tour starts', () => {
    expect(describeTour(createTour(), playing())).toBe('Pick a mission and press Start.');
  });

  it('says where the hero is while the tour plays', () => {
    const game = playing();
    const { number, name, zones } = missionAt(MISSION);

    expect(describeTour(touring(game), game)).toContain(`${number} ${name} · ${zones[0].label}`);
  });

  it('says the mission is over once it ends', () => {
    const game = playing();
    const tour = touring(game);
    tour.ended = true;
    const { number, name } = missionAt(MISSION);

    expect(describeTour(tour, game)).toBe(
      `${number} ${name} is over. Press Start to see it again.`,
    );
  });
});
