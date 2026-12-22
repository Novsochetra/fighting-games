import { afterEach, describe, expect, it } from 'vitest';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { isRiding } from '../../../src/sim/stage/exits.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { FIGHT_LIFT, fightRideGame } from '../../support/fight-ride.js';
import { press, release, runTicks, tap } from '../../support/test-game.js';

const LIMIT = 4000;

let leave = () => {};

function board(options) {
  const setting = fightRideGame(options);
  leave = setting.leave;
  runTicks(setting.game, 2);

  return setting;
}

afterEach(() => leave());

const standing = (game) =>
  game.fighters.filter((fighter) => fighter.side === 'enemy' && fighter.state !== 'ko');

const keepUp = (game) => {
  for (const hero of [game.player, game.partner].filter(Boolean)) {
    hero.hp = hero.maxHp;
  }
};

function waitFor(game, happens) {
  for (let i = 0; i < LIMIT && !happens(); i++) {
    keepUp(game);
    runTicks(game, 1);
  }

  expect(happens()).toBe(true);
}

function rideOut(game, onTick = () => {}) {
  let aboard = 0;
  for (let i = 0; i < LIMIT && isRiding(game); i++) {
    const foes = standing(game);
    if (foes.length && i % 60 === 0) {
      aboard += foes.length;
      foes.forEach((foe) => knockOut(game, foe, 1));
    }

    keepUp(game);
    runTicks(game, 1);
    onTick(game);
  }

  return aboard;
}

describe('a fight on a lift', () => {
  it('stops for the raiders of each fight and lands in the zone ahead once they are beaten', () => {
    const { game, exit } = board();
    const deck = { left: exit.x + exit.shift, right: exit.x + exit.shift + exit.width };
    const aboard = rideOut(game, () => {
      if (isRiding(game)) {
        const all = game.fighters.filter((fighter) => fighter.state !== 'ko');
        expect(all.every(({ x }) => x >= deck.left && x <= deck.right)).toBe(true);
      }
    });

    const kinds = FIGHT_LIFT.fights.flatMap((fight) => fight.kinds);
    expect(aboard).toBe(kinds.length);
    expect(game.stage.zoneIndex).toBe(1);
    expect(game.arena).toBeNull();
    expect(game.stage.landed).toBe(game.player.x);
  });

  it('stands still while a raider does, the clock running on', () => {
    const { game } = board();
    waitFor(game, () => standing(game).length === 2);
    const { time } = game.stage.exit;
    const { playTime } = game;
    keepUp(game);
    runTicks(game, 50);

    expect(game.stage.exit.time).toBe(time);
    expect(game.playTime).toBeGreaterThan(playTime);
  });

  it('leaves the hero his blows: he strikes a raider on the deck', () => {
    const { game } = board();
    waitFor(game, () => standing(game).length === 2);
    const foe = standing(game)[1];
    const { hp } = foe;
    Object.assign(game.player, { x: foe.x - 22, facing: 1, state: 'idle', move: null });
    tap(game, 'light');
    runTicks(game, 14);

    expect(foe.hp).toBeLessThan(hp);
  });

  it('keeps a hero who runs for the edge aboard, and lets him down out of a jump at the top', () => {
    const { game, exit } = board();
    const right = exit.x + exit.shift + exit.width;
    press(game, 'right');
    runTicks(game, 40);
    release(game, 'right');
    expect(game.player.x).toBeLessThan(right);

    rideOut(game, () => {
      if (game.stage.exit && game.stage.exit.length - game.stage.exit.time === 8) {
        tap(game, 'jump');
      }
    });
    runTicks(game, 80);

    expect(game.player.airborne).toBe(false);
    expect(game.player.y).toBe(groundAt(game.terrain, game.player.x));
  });
});

describe('a fight on a lift for two heroes', () => {
  it('carries both through it, on the deck', () => {
    const { game, exit } = board({ partner: 'ember' });
    expect(isRiding(game)).toBe(true);
    rideOut(game);

    const left = exit.x + exit.shift;
    expect(game.stage.zoneIndex).toBe(1);
    for (const hero of [game.player, game.partner]) {
      expect(hero.x).toBeGreaterThan(left);
      expect(hero.x).toBeLessThan(left + exit.width);
      expect(hero.y).toBe(groundAt(game.terrain, hero.x));
    }
  });
});
