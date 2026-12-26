import { afterEach, describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { isRiding } from '../../../../src/sim/stage/exits.js';
import { stepLiftOff } from '../../../../src/sim/stage/lift-off.js';
import { FIGHT_LIFT, fightRideGame } from '../../../support/fight-ride.js';
import { runTicks } from '../../../support/test-game.js';

const LIFT = { ...FIGHT_LIFT, fights: undefined };
let setting;

function arriveWith(asked, partner = null) {
  setting = fightRideGame({ exit: { ...LIFT, ...asked }, partner });
  const { game } = setting;
  for (let i = 0; i < 400 && (game.stage.exit || i < 2); i++) {
    runTicks(game, 1);
  }

  expect(isRiding(game)).toBe(false);
  expect(game.stage.zoneIndex).toBe(1);

  return game;
}

const step = (game, ticks) => Array.from({ length: ticks }, () => stepLiftOff(game));
const deckOf = () => {
  const { exit } = MISSIONS[0].zones[0];
  const left = exit.x + exit.shift;

  return { left, right: left + exit.width };
};

afterEach(() => setting.leave());

describe('a lift that is wound up again (`liftsOff`)', () => {
  it('waits while a hero stands on it or right beside it', () => {
    const game = arriveWith({ liftsOff: true });
    game.player.x = deckOf().right + 6;
    step(game, 30);

    expect(game.stage.liftOff).toBeUndefined();
  });

  it('goes once the hero has stepped off, and does not come back for him', () => {
    const game = arriveWith({ liftsOff: true });
    game.player.x = deckOf().right + 40;
    step(game, 10);
    game.player.x = deckOf().left + 20;
    step(game, 10);

    expect(game.stage.liftOff).toBe(19);
  });

  it('waits for both heroes of a run for two', () => {
    const game = arriveWith({ liftsOff: true }, 'moss');
    game.player.x = deckOf().right + 60;
    game.partner.x = deckOf().left + 20;
    step(game, 10);
    expect(game.stage.liftOff).toBeUndefined();

    game.partner.x = deckOf().right + 40;
    step(game, 10);
    expect(game.stage.liftOff).toBe(9);
  });

  it('stays where it is on every other road', () => {
    const game = arriveWith({});
    game.player.x = deckOf().right + 60;
    runTicks(game, 30);

    expect(game.stage.liftOff).toBeUndefined();
  });
});
