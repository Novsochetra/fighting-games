import { describe, expect, it } from 'vitest';
import {
  stepSwing,
  strikeDeck,
  SWING_TICKS,
  swingOf,
  tiltOf,
} from '../../../../src/sim/stage/ride-swing.js';
import { createPlayingGame } from '../../../support/test-game.js';

function hanging(asked = { swings: true }) {
  const game = createPlayingGame();
  const { player } = game;
  game.fighters = [player];

  const carrier = { x: player.x - 40, width: 80 };

  return { game, player, ride: { ...asked, carrier, to: { floor: player.y } } };
}

function swung({ game, ride }) {
  return Array.from({ length: SWING_TICKS + 4 }, () => {
    const place = swingOf(ride);
    stepSwing(game, ride);

    return place;
  });
}

describe('a hanging deck something comes down on', () => {
  it('dips by the weight at once, swings back over its place and comes to rest', () => {
    const setting = hanging();
    strikeDeck(setting.game, setting.ride, { x: setting.player.x + 20, by: 3 });
    const places = swung(setting);

    expect(places[0].dip).toBe(3);
    expect(Math.min(...places.map(({ dip }) => dip))).toBeLessThan(0);
    expect(places.some(({ aside }) => aside > 0)).toBe(true);
    expect(places.at(-1)).toEqual({ dip: 0, aside: 0 });
  });

  it('swings away from the end that was struck', () => {
    const setting = hanging();
    strikeDeck(setting.game, setting.ride, { x: setting.player.x - 20, by: 3 });

    expect(swung(setting).find(({ aside }) => aside !== 0).aside).toBeLessThan(0);
  });

  it('feels a hero who lands from a jump, once', () => {
    const { game, player, ride } = hanging();
    player.airborne = true;
    stepSwing(game, ride);
    expect(ride.swing).toBeUndefined();

    player.airborne = false;
    stepSwing(game, ride);
    expect(ride.swing).toMatchObject({ time: 0, by: 1 });

    stepSwing(game, ride);
    expect(ride.swing.time).toBe(1);
  });

  it('feels a heavy blow that lands on its planks, and no light one', () => {
    const { game, player, ride } = hanging();
    Object.assign(player, { hitShake: 4, hitstop: 4 });
    stepSwing(game, ride);
    expect(ride.swing).toBeUndefined();

    Object.assign(player, { hitShake: 9, hitstop: 9 });
    stepSwing(game, ride);
    expect(ride.swing.by).toBe(2);
  });

  it('goes down first at the end that was struck, and more on one that gives more', () => {
    const tiltAfter = (swings, aside) => {
      const { game, player, ride } = hanging({ swings });
      strikeDeck(game, ride, { x: player.x + aside, by: 1 });

      return tiltOf(ride);
    };

    expect(tiltAfter(true, -20)).toBe(1);
    expect(tiltAfter(true, 20)).toBe(-1);
    expect(tiltAfter(2, 20)).toBe(-2);
  });

  it('hangs lower at its heavier end, slowly, and is level as it sets the heroes down', () => {
    const { game, player, ride } = hanging();
    Object.assign(ride, { time: 0, length: 400 });
    player.x += 30;
    stepSwing(game, ride);
    const first = tiltOf(ride);
    for (let i = 0; i < 90; i++) {
      stepSwing(game, ride);
    }

    expect(first).toBeLessThan(0);
    expect(first).toBeGreaterThan(-0.2);
    expect(tiltOf(ride)).toBeLessThan(-0.6);

    ride.time = ride.length;
    expect(tiltOf(ride)).toBeCloseTo(0);
  });

  it('keeps still on a ride that does not ask for it', () => {
    const { game, player, ride } = hanging({});
    strikeDeck(game, ride, { x: player.x, by: 3 });
    stepSwing(game, ride);

    expect(swingOf(ride)).toEqual({ dip: 0, aside: 0 });
    expect(tiltOf(ride)).toBe(0);
    expect(game.particles).toHaveLength(0);
  });
});
