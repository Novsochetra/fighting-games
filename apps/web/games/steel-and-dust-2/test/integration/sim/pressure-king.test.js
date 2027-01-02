import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import {
  BOMBS,
  CRUSHER,
  FLOOD,
  WAKE,
  WALK,
} from '../../../src/data/enemies/pressure-king-beats.js';
import { weightNow } from '../../../src/sim/bosses/gravity-warden/weight.js';
import { ledgesOf, placeFor } from '../../../src/sim/bosses/pressure-king/place.js';
import { isExposed } from '../../../src/sim/combat/exposed.js';
import { heroesOf } from '../../../src/sim/coop/heroes.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { playBySigns } from '../../support/pressure-king-bot.js';
import {
  at,
  duelWithPressureKing,
  FLOOR,
  heal,
  LEDGE_UP,
  meetPressureKing,
  playMove,
  WIDE,
} from '../../support/pressure-king-duel.js';
import { stand } from '../../support/ride-game.js';
import { seededRandom } from '../../support/seeded-random.js';
import { lowestRow, readSheet } from '../../support/sheet-cells.js';
import { press, release, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const BLOWS = [
  'kingHarpoon',
  'kingTwoHarpoons',
  'kingCrusher',
  'kingDrillRun',
  'kingBombs',
  'kingPressure',
  'kingFlood',
];
const STANDS = [92, 192, 292];
// how long a player takes to see a sign and do something about it
const SEES_IT_IN = 10;

const withPlace = (game, move, { hero, king }) => {
  stand(game, game.player, at(hero));
  game.boss.x = at(king);
  const { x, facing } = placeFor(game, game.boss, move);

  return { hero, king: x - at(0), facing };
};

describe('the Pressure King', () => {
  beforeEach(() => {
    Math.random = seededRandom(31);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('sleeps in the dock, wakes in the lightning, stands up and is named', () => {
    const game = meetPressureKing();
    const { boss } = game;
    runTicks(game, 6);
    expect(boss.move.id).toBe('kingWake');
    expect(boss.duel).toMatchObject({
      ...{ pose: ['asleep', 0], lamps: { belly: false, eyes: 0 } },
    });
    expect(game.banner?.text).not.toBe('The Pressure King');
    runTicks(game, WAKE.named);
    expect(boss.duel.pose[0]).not.toBe('asleep');
    expect(game.banner).toMatchObject({ text: 'The Pressure King' });
    runTicks(game, WAKE.over - WAKE.named);
    expect(boss.move.id).not.toBe('kingWake');
    expect(boss.shown).toBe(true);
  });

  it('costs a hero who does nothing about a move some of his health, whichever it is', () => {
    for (const move of BLOWS) {
      const game = duelWithPressureKing();
      expect(playMove(game, move, { hero: 150, king: 292 }), move).toBeGreaterThan(0);
    }
  });

  it.each(BLOWS)(
    'can be got away from by who reads the signs of %s, wherever he stands',
    (move) => {
      const game = duelWithPressureKing();
      for (const roused of [false, true]) {
        for (const king of STANDS) {
          for (let hero = 14; hero < WIDE - 12; hero += 32) {
            const steer = (tick, duel) => {
              duel.roused = roused;
              if (tick >= SEES_IT_IN) {
                playBySigns(game, tick);
              }
            };
            game.boss.hp = game.boss.maxHp;
            game.boss.duel.roused = roused;
            const lost = playMove(game, move, { ...withPlace(game, move, { hero, king }), steer });
            expect(lost, `${hero} before ${king}, ${roused ? 'roused' : 'calm'}`).toBe(0);
          }
        }
      }
    },
  );

  it.each(['kingCrusher', 'kingDrillRun'])(
    'goes under who stands on a ledge with %s, on either side',
    (move) => {
      const game = duelWithPressureKing();
      const { player, boss } = game;
      for (const ledge of ledgesOf(game, boss.duel)) {
        const hero = ledge.x + ledge.width / 2;
        const steer = () => Object.assign(player, { x: hero, y: ledge.y });
        const way = withPlace(game, move, { hero: hero - at(0), king: 192 });
        expect(playMove(game, move, { ...way, steer })).toBe(0);
      }
    },
  );

  it('throws no hero off the screen, nor himself leaves it', () => {
    const game = duelWithPressureKing();
    const { player, boss } = game;
    for (const move of BLOWS) {
      for (const hero of [12, WIDE - 12]) {
        const steer = () => {
          expect(player.x).toBeGreaterThanOrEqual(at(0));
          expect(player.x).toBeLessThanOrEqual(at(WIDE));
          expect(STANDS.map(at).some((x) => Math.abs(boss.x - x) <= WALK.at[3])).toBe(true);
        };
        playMove(game, move, { ...withPlace(game, move, { hero, king: 192 }), steer });
      }
    }
  });

  it('loses four times as much to a blow while his window stands open', () => {
    const game = duelWithPressureKing();
    const { boss } = game;
    const costOf = (move) => {
      boss.hp = boss.maxHp;
      const strikesOnce = (tick) => (tick === 6 ? press : release)(game, 'light');
      playMove(game, move, { ticks: 26, king: 192, facing: -1, hero: 146, steer: strikesOnce });

      return boss.maxHp - boss.hp;
    };
    const shut = costOf('kingWait');
    expect(shut).toBeGreaterThan(0);
    expect(costOf('kingStuck') / shut).toBeCloseTo(4, 0);
    expect(isExposed(boss)).toBe(true);
  });

  it('gets a bomb back in his window from a hero who strikes it, and stands open', () => {
    const game = duelWithPressureKing();
    const { boss } = game;
    const lands = BOMBS.throws + BOMBS.flies;
    const strikes = (tick) =>
      (tick > lands - 12 && tick % 8 === 0 ? press : release)(game, 'light');
    const lost = playMove(game, 'kingBombs', { ticks: lands + 46, hero: 120, steer: strikes });
    expect(lost).toBe(0);
    expect(boss.move.id).toBe('kingStruck');
    expect(boss.hp).toBeLessThan(boss.maxHp - 20);
  });

  it('strikes both heroes of a run for two, and throws the bombs to the one he does not look at', () => {
    const game = duelWithPressureKing({ partner: 'ember' });
    const heroes = heroesOf(game);
    const { boss } = game;
    heal(game);
    Object.assign(boss, { x: at(192), facing: -1 });
    heroes.forEach((hero, i) => stand(game, hero, at(136 + i * 8)));
    startMove(game, boss, 'kingCrusher');
    runTicks(game, CRUSHER.lands + 4);
    heroes.forEach((hero) => expect(hero.hp).toBeLessThan(hero.maxHp));

    stand(game, heroes[0], at(160));
    stand(game, heroes[1], at(340));
    game.projectiles = [];
    startMove(game, boss, 'kingBombs');
    runTicks(game, BOMBS.throws + 2);
    const [first] = game.projectiles.filter(({ kind }) => kind === 'kingBomb');
    const [near, far] = heroes.map(({ x }) => Math.abs(first.to.x - x));
    expect(far).toBeLessThan(near);
  });
});

describe('the flood of the Pressure King', () => {
  beforeEach(() => {
    Math.random = seededRandom(31);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  // another boss's ultimate takes the weight off everyone: his was taken for one that says how much
  it('leaves a hero his weight, so he can jump out of the water', () => {
    const game = duelWithPressureKing();
    const { player } = game;
    let highest = FLOOR;
    const jumps = (tick) => {
      (tick % 60 < 20 ? press : release)(game, 'jump');
      highest = Math.min(highest, player.y);
      expect(weightNow(game)).toBe(1);
    };
    playMove(game, 'kingFlood', { ticks: FLOOD.stands, hero: 192, steer: jumps });
    expect(FLOOR - highest).toBeGreaterThan(LEDGE_UP);
  });

  it('leaves dry who stands on a ledge, and strikes who stays down again and again', () => {
    const game = duelWithPressureKing();
    const { player } = game;
    const [ledge] = ledgesOf(game, game.boss.duel);
    const keepUp = () => Object.assign(player, { x: ledge.x + 30, y: ledge.y });
    expect(playMove(game, 'kingFlood', { ticks: FLOOD.over, hero: 40, steer: keepUp })).toBe(0);
    // he is spared one of the three as he gets up
    expect(playMove(game, 'kingFlood', { ticks: FLOOD.over, hero: 192 })).toBe(32);
  });
});

describe('his feet as he walks', () => {
  const { sprite, image, cellOf } = readSheet('pressureKing');
  const SOLE = 4;
  const SLIDES = 3;

  // the columns of each foot that is on the floor, from his middle
  function feetOf([strip, frame]) {
    const cell = cellOf(strip, frame);
    const floor = lowestRow(image, cell);
    const feet = [];
    for (let x = 0; x < cell.width; x++) {
      const isDown = image.alpha(cell.left + x, cell.top + floor - SOLE) > 0;
      const last = feet[feet.length - 1];
      if (isDown && last && x - last.to < 6) {
        last.to = x;
      } else if (isDown) {
        feet.push({ from: x, to: x });
      }
    }

    return feet.map(({ from, to }) => (from + to) / 2 - sprite.feetX);
  }

  it.each([-1, 1])('stay where they came down from one picture to the next (%i)', (way) => {
    const game = duelWithPressureKing();
    const { boss } = game;
    stand(game, game.player, at(way > 0 ? 340 : 40));
    Object.assign(boss, { x: at(192), facing: way });
    boss.duel.goes = { x: at(192 + way * 100), facing: way };
    startMove(game, boss, 'kingWalk');
    let before = null;
    let swaps = 0;
    for (let i = 0; i < WALK.over; i++) {
      runTicks(game, 1);
      const feet = feetOf(boss.duel.pose).map((x) => boss.x - boss.facing * x);
      if (before && before.join() !== feet.join()) {
        swaps++;
        const slid = feet.map((x) => Math.min(...before.map((last) => Math.abs(last - x))));
        expect(Math.min(...slid), `as ${boss.duel.pose} comes`).toBeLessThanOrEqual(SLIDES);
      }

      before = feet;
    }

    expect(swaps).toBe(WALK.swaps.length);
    expect(boss.x).toBeCloseTo(at(192 + way * 100));
  });
});
