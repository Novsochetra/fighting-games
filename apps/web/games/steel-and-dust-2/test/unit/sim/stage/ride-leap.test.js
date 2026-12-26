import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { ENEMY_SPRITES } from '../../../../src/data/enemies/enemy-sprites.js';
import { LEAP_SHEET } from '../../../../src/data/enemies/neak-pean-sheets.js';
import { POOLS_EXIT } from '../../../../src/data/missions/specs/25-neak-pean-exits.js';
import { fightersAboard } from '../../../../src/render/ride/ride-fight.js';
import { holdForRaiders } from '../../../../src/sim/stage/ride-fights.js';
import { leapFrame } from '../../../../src/sim/stage/ride-leap.js';
import { startRide } from '../../../../src/sim/stage/ride.js';
import { FIGHT_LIFT, fightRideGame } from '../../../support/fight-ride.js';

const [ledge, rope] = POOLS_EXIT.fights;
// the deck of the hoist, and how much of its left end the lamp takes
const HOIST = { ...FIGHT_LIFT, width: POOLS_EXIT.width };
const LAMP = 22;

let setting;

function board(fight) {
  setting = fightRideGame({ exit: { ...HOIST, fights: [{ ...fight, at: 0.3 }] } });
  startRide(setting.game, setting.exit);
  setting.game.stage.exit.time = 80;
}

function pictures(i, ticks = 110) {
  const { game } = setting;
  const { exit: ride } = game.stage;
  const seen = [];
  let raider = null;
  for (let tick = 0; tick < ticks; tick++) {
    holdForRaiders(game, ride);
    raider ??= ride.boarders[i].raider;
    seen.push({ frame: leapFrame(raider)?.[1] ?? null, x: raider.x, y: raider.y });
    raider.hitstop = Math.max(0, raider.hitstop - (raider.airborne ? 0 : 1));
  }

  const frames = seen.map(({ frame }) => frame);
  const order = frames.filter((frame, at) => at === 0 || frame !== frames[at - 1]);

  return { raider, seen, order };
}

describe('a raider who leaps from the gallery', () => {
  beforeEach(() => board(ledge));
  afterEach(() => setting.leave());

  it('gathers himself, goes up, tucks, reaches for the deck and takes the landing in his knees', () => {
    expect(pictures(0).order).toEqual([0, 1, 2, 3, 4, 5, 6, null]);
  });

  it('crouches for eight ticks before he leaves the sill', () => {
    const { seen } = pictures(0);
    const crouched = seen.filter(({ frame }) => frame === 0 || frame === 1);

    expect(crouched).toHaveLength(8);
    expect(new Set(crouched.map(({ x }) => x)).size).toBe(1);
  });

  it('comes down clear of the lamp', () => {
    const { x } = setting.game.stage.exit.carrier;

    expect(pictures(0).raider.x).toBeGreaterThan(x + LAMP);
  });

  it('is off his stride at once if he is struck as he lands', () => {
    const { raider } = pictures(0, 34);
    expect(leapFrame(raider)).not.toBeNull();

    raider.state = 'hurt';
    expect(leapFrame(raider)).toBeNull();
  });
});

describe('a raider who comes down the rope', () => {
  beforeEach(() => board(rope));
  afterEach(() => setting.leave());

  it('is seen sliding down over the middle of the deck before he leaps off', () => {
    const { game } = setting;
    const { exit: ride } = game.stage;
    holdForRaiders(game, ride);
    const [{ raider }] = ride.boarders;
    const top = raider.y;
    for (let i = 0; i < 20; i++) {
      holdForRaiders(game, ride);
    }

    const { x, width } = ride.carrier;
    expect(raider.y).toBeGreaterThan(top + 60);
    expect(Math.abs(raider.x - (x + width / 2))).toBeLessThan(8);
    expect(fightersAboard(game, ride)).toContain(raider);
    expect(fightersAboard(game, ride)).not.toContain(ride.boarders[1].raider);
  });
});

describe("the leaps' own sheet", () => {
  it.each([...new Set([...ledge.kinds, ...rope.kinds])])('has the strips of the %s', (kind) => {
    const { strips } = ENEMY_SPRITES[LEAP_SHEET];

    expect(Object.keys(strips)).toEqual(expect.arrayContaining([`${kind}Wait`, `${kind}Leap`]));
  });
});
