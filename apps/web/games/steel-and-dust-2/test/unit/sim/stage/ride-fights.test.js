import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { knockOut } from '../../../../src/sim/combat/knock-out.js';
import {
  deckArena,
  holdForRaiders,
  isFightingRide,
  rideFights,
} from '../../../../src/sim/stage/ride-fights.js';
import { startRide } from '../../../../src/sim/stage/ride.js';
import { FIGHT_LIFT, fightRideGame } from '../../../support/fight-ride.js';

let setting;

beforeEach(() => {
  setting = fightRideGame();
  startRide(setting.game, setting.exit);
});

afterEach(() => setting.leave());

const raiders = (game) => game.fighters.filter((fighter) => fighter.side === 'enemy');

function setClock(ride, time) {
  ride.time = time;
}

function hold(ticks) {
  const held = [];
  for (let i = 0; i < ticks; i++) {
    held.push(holdForRaiders(setting.game, setting.game.stage.exit));
  }

  return held;
}

describe('a ride that raiders come aboard', () => {
  it('takes its own copy of its fights, and one without any has none', () => {
    const { fights, boarders } = rideFights({ fights: FIGHT_LIFT.fights });

    expect(fights).toEqual(FIGHT_LIFT.fights);
    expect(fights[0]).not.toBe(FIGHT_LIFT.fights[0]);
    expect(boarders).toEqual([]);
    expect(rideFights({})).toBeUndefined();
  });

  it('holds everyone to its deck, where it lands', () => {
    const { game, exit } = setting;
    const left = exit.x + exit.shift;

    expect(isFightingRide(game)).toBe(true);
    expect(deckArena(exit)).toEqual({ left, right: left + exit.width });
    expect(deckArena({ ...exit, fights: undefined })).toBeNull();
    expect(game.arena).toEqual({ left, right: left + exit.width });
  });

  it('runs on until the first fight is due, then stops for it', () => {
    const { exit: ride } = setting.game.stage;
    setClock(ride, 40);
    expect(hold(1)).toEqual([false]);

    setClock(ride, 80);
    expect(hold(1)).toEqual([true]);
    expect(ride.boarders).toHaveLength(2);
    expect(ride.fights).toHaveLength(1);
  });
});

describe('the raiders on their way aboard', () => {
  it('come over both ends of the deck in turn, up from the water or level off a ledge', () => {
    const { exit: ride } = setting.game.stage;
    const { x, width } = ride.carrier;
    setClock(ride, 80);
    hold(1);
    const [first, second] = ride.boarders;

    expect(first.start.x).toBeLessThan(x);
    expect(second.start.x).toBeGreaterThan(x + width);
    expect(first.start.y).toBeGreaterThan(ride.to.floor);
    expect(second.wait).toBeGreaterThan(first.wait);

    ride.boarders = [];
    setClock(ride, 130);
    hold(1);

    expect(ride.boarders[0].start.x).toBeGreaterThan(x + width);
    expect(ride.boarders[0].start.y).toBe(ride.to.floor);
  });

  it('are no fighters until they land inside the deck, facing the hero', () => {
    const { game } = setting;
    const { exit: ride } = game.stage;
    setClock(ride, 80);
    hold(12);
    expect(raiders(game)).toHaveLength(0);

    hold(60);
    const { x, width } = ride.carrier;
    const [first, second] = raiders(game);

    expect(ride.boarders).toEqual([]);
    expect(first).toMatchObject({ kind: 'knife', onRide: true, airborne: false, facing: 1 });
    expect(second).toMatchObject({ kind: 'grunt', onRide: true, facing: -1 });
    expect(first.y).toBe(ride.to.floor);
    expect(first.x).toBeGreaterThan(x);
    expect(second.x).toBeLessThan(x + width);
  });
});

describe('the lift while they stand on its deck', () => {
  it('goes on once the last of them is down', () => {
    const { game } = setting;
    setClock(game.stage.exit, 80);
    expect(hold(120).every(Boolean)).toBe(true);

    raiders(game).forEach((raider) => knockOut(game, raider, 1));

    expect(hold(1)).toEqual([false]);
  });

  it('waits for a hero to get up, never carrying the fallen on', () => {
    const { game } = setting;
    game.player.state = 'ko';

    expect(hold(1)).toEqual([true]);

    game.player.state = 'idle';

    expect(hold(1)).toEqual([false]);
  });

  it('never stops for a ride that has no fights', () => {
    expect(holdForRaiders(setting.game, { boarders: [] })).toBe(false);
  });
});
