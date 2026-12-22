import { describe, expect, it } from 'vitest';
import { LOCK, MISSILE, RAIL_COUNT } from '../../../src/data/rules.js';
import { flyMissiles, launch } from '../../../src/sim/launching.js';
import { keepLock } from '../../../src/sim/lock.js';
import { isLocked } from '../../../src/sim/seat.js';
import { flatLand } from '../../support/land.js';
import { STEP, openSkies, seatAt } from '../../support/pilots.js';

// Both fly north, the shooter `gap` metres behind the prey.
function chase({ gap = 800, look = 0 } = {}) {
  const you = seatAt(1);
  const prey = seatAt(11, { z: 1000 + gap, look });

  return { you, prey, match: openSkies([you, prey]) };
}

const lockFor = (seats, seconds) => {
  let announced = 0;
  for (let time = 0; time < seconds; time += STEP) {
    announced += keepLock(seats[0], seats, STEP) ? 1 : 0;
  }

  return announced;
};

function flyUntilSpent(match, each = () => {}) {
  for (let i = 0; i < 300 && match.missiles.length; i++) {
    each(match.missiles[0]);
    flyMissiles(match, STEP);
  }
}

describe('missile lock', () => {
  it('builds on a jet held in sight, and says so once', () => {
    const { you, prey } = chase();
    lockFor([you, prey], LOCK.seconds / 2);
    expect(isLocked(you)).toBe(false);
    expect(lockFor([you, prey], 1)).toBe(1);
    expect(isLocked(you)).toBe(true);
  });

  it('takes twice as long on the stealth wing', () => {
    const { you, prey } = chase({ look: 2 });
    lockFor([you, prey], LOCK.seconds * 1.6);
    expect(isLocked(you)).toBe(false);
    lockFor([you, prey], LOCK.seconds);
    expect(isLocked(you)).toBe(true);
  });

  it('finds nothing behind, out of reach, or under a shield', () => {
    const behind = chase({ gap: -800 });
    const far = chase({ gap: LOCK.reach + 100 });
    const shielded = chase();
    shielded.prey.shield = 2;

    for (const { you, prey } of [behind, far, shielded]) {
      lockFor([you, prey], 2);
      expect(you.lock.target).toBeNull();
    }
  });
});

describe('missiles', () => {
  it('empties one rail a shot, and none when all are reloading', () => {
    const { you, match } = chase();
    for (let i = 0; i < RAIL_COUNT; i++) {
      expect(launch(match, you)).toBe(true);
    }

    expect(launch(match, you)).toBe(false);
    expect(new Set(match.missiles.map(({ id }) => id)).size).toBe(RAIL_COUNT);
  });

  it('flies into the jet it was locked on and takes its hull', () => {
    const { you, prey, match } = chase();
    lockFor([you, prey], 1);
    launch(match, you);
    flyUntilSpent(match);

    expect(prey.hull).toBe(prey.aircraft.fight.hull - MISSILE.damage);
    expect(match.drain().map(({ type }) => type)).toContain('strike');
  });

  it('is thrown off by a roll as it closes, not by one rolled while it is still far', () => {
    const { you, prey, match } = chase({ gap: 1200 });
    lockFor([you, prey], 1);
    launch(match, you);
    match.roll(prey, 1);
    expect(match.missiles[0].target).toBe(prey.id);

    prey.jet.rollLeft = 0;
    flyUntilSpent(match, (missile) => {
      if (missile.gap < MISSILE.dodge * 0.8) {
        match.roll(prey, 1);
      }
    });

    expect(match.drain().map(({ type }) => type)).toContain('dodged');
    expect(prey.hull).toBe(prey.aircraft.fight.hull);
  });

  it('flies to the ground ahead when nobody is locked, and hurts nobody there', () => {
    const { you, prey, match } = chase({ gap: -900 });
    launch(match, you);
    const [missile] = match.missiles;
    expect(missile.target).toBeNull();
    expect(missile.mark[1]).toBe(flatLand().height(missile.mark[0], missile.mark[2]));
    flyUntilSpent(match);

    expect(match.missiles).toEqual([]);
    expect(prey.hull).toBe(prey.aircraft.fight.hull);
  });
});
