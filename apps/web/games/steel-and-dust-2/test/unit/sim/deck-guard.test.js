import { describe, expect, it } from 'vitest';
import { blockHit } from '../../../src/sim/combat/block-hit.js';
import { createFighter } from '../../../src/sim/fighters/create-fighter.js';
import { createPlayingGame } from '../../support/test-game.js';

function facing(guards) {
  const game = createPlayingGame();
  const { player } = game;
  const raiders = [30, 60].map((away) => {
    const raider = createFighter('enemy', 'oarsman', player.x + away, player.y);

    return Object.assign(raider, { facing: -1, state: 'idle' });
  });
  game.fighters = [player, ...raiders];
  game.stage.exit = guards ? { phase: 'ride', guards } : null;

  return { game, player, raiders };
}

const strike = ({ game, player }, target) =>
  blockHit(game, { attacker: player, target, move: { damage: 6 }, x: target.x, y: target.y - 20 });

const words = ({ game }) => game.floaters.filter(({ text }) => text === 'block');

describe('a shield on a ride that asks how long it is held up (`guards`)', () => {
  it('says its word once for a guard, over its bearer`s head', () => {
    const setting = facing(3);
    const [raider] = setting.raiders;
    strike(setting, raider);
    strike(setting, raider);

    expect(words(setting)).toHaveLength(1);
    expect(words(setting)[0].x).toBe(raider.x);
    expect(words(setting)[0].y).toBeLessThan(raider.y - 40);
  });

  it('never leaves two words standing over two raiders', () => {
    const setting = facing(3);
    setting.raiders.forEach((raider) => strike(setting, raider));

    expect(words(setting)).toHaveLength(1);
    expect(words(setting)[0].x).toBe(setting.raiders[1].x);
  });

  it('comes down after so many blows, and its bearer swings', () => {
    const setting = facing(2);
    const [raider] = setting.raiders;
    strike(setting, raider);
    expect(raider.state).toBe('idle');

    strike(setting, raider);
    expect(raider.state).toBe('attack');
    expect(raider.move.name).toBe('Oar Sweep');
  });

  it('is a new guard once a blow has got through', () => {
    const setting = facing(2);
    const [raider] = setting.raiders;
    strike(setting, raider);
    raider.hp -= 6;
    strike(setting, raider);

    expect(raider.state).toBe('idle');
    expect(words(setting)).toHaveLength(1);
  });

  it('is held up for good everywhere else, a word for every blow', () => {
    const setting = facing(null);
    const [raider] = setting.raiders;
    [1, 2, 3].forEach(() => strike(setting, raider));

    expect(raider.state).toBe('idle');
    expect(words(setting)).toHaveLength(3);
  });
});
