import { describe, expect, it } from 'vitest';
import { MEND_AFTER, RETURN_SECONDS, SHIELD_SECONDS } from '../../../src/data/rules.js';
import { fall, hurt, mend } from '../../../src/sim/combat.js';
import { flatLand } from '../../support/land.js';
import { STEP, openSkies, seatAt } from '../../support/pilots.js';

const duel = (rules) => {
  const [you, rival] = [seatAt(1), seatAt(11, { x: 3000, control: 'far' })];

  return { you, rival, match: openSkies([you, rival], { rules }) };
};

const typesOf = (match) => match.drain().map(({ type }) => type);

describe('taking hits', () => {
  it('counts a fall for the fallen and a point for the one who shot', () => {
    const { you, rival, match } = duel();
    hurt(match, you, { by: rival.id, damage: you.hull, weapon: 'missile' });

    expect([you.alive, you.hull, you.downs]).toEqual([false, 0, 1]);
    expect([rival.points, rival.downs]).toEqual([1, 0]);
    expect(typesOf(match)).toEqual(['hurt', 'down']);
  });

  it('gives no point to a pilot for their own fall, or to nobody', () => {
    const { you, rival, match } = duel();
    fall(match, you, you.id);
    fall(match, rival, 0);

    expect([you.points, you.downs, rival.points, rival.downs]).toEqual([0, 1, 0, 1]);
  });

  it('hurts nobody who is shielded, down, or in a match that is not flying', () => {
    const { you, match } = duel();
    const shot = { by: 11, damage: 500, weapon: 'missile' };
    you.shield = 1;
    hurt(match, you, shot);
    you.shield = 0;
    match.phase = 'over';
    hurt(match, you, shot);

    expect([you.alive, you.hull]).toEqual([true, you.aircraft.fight.hull]);
  });

  it('leaves the count to the room when the match is online', () => {
    const told = [];
    const { you, rival, match } = duel();
    match.link = { down: (...ids) => told.push(ids) };
    hurt(match, you, { by: rival.id, damage: 500, weapon: 'gun' });

    expect(told).toEqual([[you.id, rival.id]]);
    expect([you.downs, rival.points]).toEqual([0, 0]);
  });
});

describe('coming back', () => {
  it('returns a fallen jet whole and shielded after a short wait, above the ground', () => {
    const { you, match } = duel();
    fall(match, you, 11);
    const steps = Math.ceil(RETURN_SECONDS / STEP) + 1;
    for (let i = 0; i < steps; i++) {
      match.step(STEP, { turn: 0, pitch: 0, burner: false });
    }

    expect(you.alive).toBe(true);
    expect(you.hull).toBe(you.aircraft.fight.hull);
    expect(you.shield).toBeGreaterThan(SHIELD_SECONDS - 0.2);
    expect(you.jet.y).toBeGreaterThan(flatLand().height(you.jet.x, you.jet.z) + 200);
    expect(typesOf(match)).toContain('back');
  });

  it('mends the hull only after a quiet while, and never past full', () => {
    const { you } = duel();
    you.hull = 40;
    mend(you, MEND_AFTER);
    expect(you.hull).toBe(40);
    mend(you, 1);
    expect(you.hull).toBeGreaterThan(40);
    mend(you, 100);
    expect(you.hull).toBe(you.aircraft.fight.hull);
  });
});

describe('the end of a match', () => {
  it('ends at the goal and names the pilot who reached it', () => {
    const { you, rival, match } = duel({ goal: 1 });
    hurt(match, rival, { by: you.id, damage: 500, weapon: 'gun' });
    match.step(STEP, { turn: 0, pitch: 0 });

    expect([match.phase, match.winner]).toEqual(['over', you.id]);
  });

  it('ends on the clock with no winner when nobody scored', () => {
    const { match } = duel({ seconds: 0.2 });
    for (let i = 0; i < 10; i++) {
      match.step(STEP, { turn: 0, pitch: 0 });
    }

    expect([match.phase, match.winner, match.left]).toEqual(['over', 0, 0]);
    expect(typesOf(match).filter((type) => type === 'over')).toHaveLength(1);
  });
});
