import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { showDamageNumber } from '../../../src/sim/combat/hit-feedback.js';

const GATHERED = MISSIONS.findIndex(({ gathersBlows }) => gathersBlows);
const PLAIN = 0;

const man = (x) => ({ side: 'enemy', def: {}, state: 'idle', x, y: 184, scale: 1, facing: -1 });

function fightOn(missionIndex) {
  const player = { side: 'player', def: {} };
  const game = { missionIndex, player, tickCount: 0, floaters: [], stage: {} };
  game.settings = { numbers: true };

  const strike = (target, damage, direction = 1) =>
    showDamageNumber(
      game,
      { attacker: player, target, x: target.x, y: 160 },
      { direction, damage },
    );
  const pass = (ticks) => {
    game.tickCount += ticks;
    game.floaters.forEach((floater) => {
      floater.time += ticks;
    });
  };

  return { game, strike, pass };
}

const textsOf = ({ floaters }) => floaters.map(({ text }) => text);

describe("the numbers of one man's blows", () => {
  it('are one that grows, and as strong as the heaviest of them', () => {
    const { game, strike, pass } = fightOn(GATHERED);
    const raider = man(100);
    strike(raider, 3);
    pass(20);
    strike(raider, 14.4);
    pass(20);
    strike(raider, 3);

    expect(textsOf(game)).toEqual(['20']);
    expect(game.floaters[0]).toMatchObject({ size: 2, time: 14 });
  });

  it('are each his own, and begin again after a breath or a long row', () => {
    const { game, strike, pass } = fightOn(GATHERED);
    const raider = man(100);
    strike(raider, 3);
    strike(man(130), 5);
    pass(30);
    strike(raider, 4);

    expect(textsOf(game)).toEqual(['3', '5', '4']);

    for (let i = 0; i < 10; i++) {
      pass(10);
      strike(raider, 1);
    }

    expect(textsOf(game).slice(2)).toEqual(['12', '2']);
  });

  it('hang by his side, off the one who strikes him, and not on his chest', () => {
    const { game, strike } = fightOn(GATHERED);
    strike(man(100), 3, 1);
    strike(man(100), 3, -1);

    expect(game.floaters.map(({ x }) => x)).toEqual([120, 80]);
  });

  it('are one each on the roads played before', () => {
    const { game, strike } = fightOn(PLAIN);
    const raider = man(100);
    strike(raider, 3);
    strike(raider, 3);

    expect(textsOf(game)).toEqual(['3', '3']);
  });
});
