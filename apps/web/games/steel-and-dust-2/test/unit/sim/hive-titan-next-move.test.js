import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { HIVE_TITAN_KIT } from '../../../src/data/enemies/boss-kits/hive-titan.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { nextMove } from '../../../src/sim/bosses/hive-titan/next-move.js';
import { seededRandom } from '../../support/seeded-random.js';

const originalRandom = Math.random;
const { skills, phaseTwo, ultimate } = HIVE_TITAN_KIT;
const missionIndex = MISSIONS.findIndex(({ boss }) => boss === 'hiveTitan');
const plain = skills.map(({ move }) => move);

function facing({ share = 1, time = 0, roused = false } = {}) {
  const hero = { state: 'idle' };
  const boss = {
    kind: 'hiveTitan',
    hp: share * 100,
    maxHp: 100,
    duel: { bag: [], time, roused },
  };
  const game = {
    mode: 'play',
    player: hero,
    fighters: [hero, boss],
    boss,
    missionIndex,
    stage: {},
  };

  return { game, boss };
}

const drifted = { id: 'hiveTitanDrift' };
const draw = ({ game, boss }, count) =>
  Array.from({ length: count }, () => nextMove(game, boss, drifted));

describe('what the Hive Titan does next', () => {
  beforeEach(() => {
    Math.random = seededRandom(3);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('is a breath after a move, and a blow after a breath', () => {
    const { game, boss } = facing();
    expect(nextMove(game, boss, { id: 'hiveTitanPalm' })).toBe('hiveTitanDrift');
    expect(plain).toContain(nextMove(game, boss, drifted));
  });

  it('begins with the two plainest, and never does the same twice in a row', () => {
    const moves = draw(facing(), 60);
    expect(moves.slice(0, 2)).toEqual(plain.slice(0, 2));
    moves.slice(1).forEach((move, i) => expect(move).not.toBe(moves[i]));
    plain.forEach((move) => expect(moves).toContain(move));
  });

  it('is his roar once at half his strength, and a blow of two at once after it', () => {
    const { game, boss } = facing({ share: 0.5 });
    expect(nextMove(game, boss, drifted)).toBe(phaseTwo.opener);
    expect(nextMove(game, boss, { id: phaseTwo.opener })).toBe(phaseTwo.swaps[plain[0]]);
  });

  it('is the last ring below a third of his strength, and not again for a while', () => {
    const { game, boss } = facing({ share: 0.3, roused: true });
    expect(nextMove(game, boss, drifted)).toBe(ultimate.move);
    expect(nextMove(game, boss, drifted)).not.toBe(ultimate.move);
    boss.duel.time = ultimate.every;
    expect(nextMove(game, boss, drifted)).toBe(ultimate.move);
  });

  it('is the rest that belongs to a move that has one', () => {
    const { game, boss } = facing();
    expect(nextMove(game, boss, { id: 'hiveTitanPalm', then: 'hiveTitanLie' })).toBe(
      'hiveTitanLie',
    );
  });

  it('is only to float when no hero stands', () => {
    const { game, boss } = facing();
    game.player.state = 'ko';
    expect(nextMove(game, boss, drifted)).toBe('hiveTitanDrift');
  });
});
