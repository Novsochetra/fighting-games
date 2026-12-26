import { describe, expect, it } from 'vitest';
import { freeWinch, stepJam, STRAINS, strainOf } from '../../../../src/sim/stage/ride-jam.js';
import { createPlayingGame } from '../../../support/test-game.js';

const JAMS = { every: 60, slips: 4, until: [0.6, 0.8] };

function jammed({ progress = 0.5, fights = [{}], jams = JAMS } = {}) {
  const game = createPlayingGame();
  const { player } = game;
  const carrier = { x: player.x - 40, width: 80 };
  const ride = { jams, fights, swings: true, carrier, to: { floor: player.y } };
  Object.assign(ride, { kind: 'lift', length: 100, time: progress * 100, brace: 0, ease: [0, 0] });

  return { game, ride };
}

const slipsIn = ({ game, ride }, ticks) =>
  Array.from({ length: ticks }, (_, tick) => tick + 1).filter(() => stepJam(game, ride));

describe('a winch the raiders have jammed', () => {
  it('holds at first, then slips a few ticks at every beat', () => {
    expect(slipsIn(jammed(), 130)).toEqual([60, 61, 62, 63, 120, 121, 122, 123]);
  });

  it('is caught with a jolt that throws grit down', () => {
    const setting = jammed();
    slipsIn(setting, 63);
    expect(setting.ride.swing).toBeUndefined();

    slipsIn(setting, 1);
    expect(setting.ride.swing).toMatchObject({ time: 0, by: 3 });
    expect(setting.game.particles.some(({ kind }) => kind === 'chunk')).toBe(true);
  });

  it('only jolts once it is as far down as that fight lets it, further in the next', () => {
    expect(slipsIn(jammed({ progress: 0.7 }), 64)).toEqual([]);
    expect(slipsIn(jammed({ progress: 0.7, fights: [] }), 64)).toHaveLength(4);
  });

  it('strains harder and harder up to the slip, and not at all once it is free', () => {
    const { game, ride } = jammed();
    const strains = Array.from({ length: 59 }, () => {
      stepJam(game, ride);

      return strainOf(ride);
    });

    expect(strains.slice(0, 60 - STRAINS).every((strain) => strain === 0)).toBe(true);
    expect(strains.at(-1)).toBeGreaterThan(0.9);
    expect(strains).toEqual([...strains].sort((first, second) => first - second));

    freeWinch(ride);
    expect(strainOf(ride)).toBe(0);
  });

  it('is no matter to a ride that does not ask for it', () => {
    const { game, ride } = jammed({ jams: null });

    expect(slipsIn({ game, ride }, 200)).toEqual([]);
    expect(strainOf(ride)).toBe(0);
  });
});
