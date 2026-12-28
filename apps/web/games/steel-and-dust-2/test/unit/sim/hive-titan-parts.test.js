import { describe, expect, it } from 'vitest';
import { placeParts } from '../../../src/sim/bosses/hive-titan/parts.js';
import { hurtBox, overlaps } from '../../../src/sim/combat/boxes.js';
import { damageOf } from '../../../src/sim/combat/hit-damage.js';

const FLOOR = 152;
const hand = (x, y, strip = 'hang') => ({ x, y, frame: [strip, 0] });

function hiveTitanWith({ hands, faceUp = 46, struck = [], heroX = 60, comes = false }) {
  const hero = { side: 'player', x: heroX, y: FLOOR, state: 'idle' };
  const game = { player: hero, fighters: [hero], settings: { difficulty: 'normal' } };
  const face = { x: 196, y: FLOOR - faceUp, frame: ['idle', 0] };
  const boss = {
    side: 'enemy',
    state: 'attack',
    x: 196,
    y: FLOOR,
    def: { boss: true, hard: 0.5 },
    duel: { floor: FLOOR, face, hands, struck, comes },
  };
  placeParts(game, boss);

  return { game, boss };
}

describe('the parts of the Hive Titan', () => {
  it('are his two claws, the nearer to the hero first', () => {
    const { boss } = hiveTitanWith({ hands: [hand(100, 130), hand(300, 130)] });
    expect(boss.parts).toHaveLength(2);
    expect(boss.x).toBe(100);
    expect(hurtBox(boss)).toMatchObject({ x: 82 });
  });

  it('are met one by one, by whatever a blow reaches', () => {
    const { boss } = hiveTitanWith({ hands: [hand(100, 130), hand(300, 130)] });
    const blow = { x: 290, y: 90, width: 20, height: 20 };
    const met = hurtBox(boss, blow);
    expect(overlaps(met, blow)).toBe(true);
    expect(met.x).toBe(282);
    const past = { x: 180, y: 90, width: 20, height: 20 };
    expect(overlaps(hurtBox(boss, past), past)).toBe(false);
  });

  it('put a hand that lies open before a nearer one that hovers', () => {
    const open = hand(300, FLOOR, 'palm');
    const { boss } = hiveTitanWith({ hands: [hand(100, 130), open], struck: [open] });
    expect(boss.x).toBe(300);
  });

  it('take in his face only while he bends over the terrace', () => {
    const hands = [hand(100, 130), hand(300, 130)];
    expect(hiveTitanWith({ hands, faceUp: 46 }).boss.parts).toHaveLength(2);
    expect(hiveTitanWith({ hands, faceUp: 33 }).boss.parts).toHaveLength(3);
  });

  it('are out of all reach while he still comes down', () => {
    const { boss } = hiveTitanWith({ hands: [hand(100, 130), hand(300, 130)], comes: true });
    expect(hurtBox(boss)).toBeNull();
  });

  it('take half of a blow while they are hard, and double while they lie open', () => {
    const { game, boss } = hiveTitanWith({ hands: [hand(100, 130), hand(300, 130)] });
    expect(damageOf(game, boss, { damage: 8 })).toBe(4);
    boss.move = { exposed: true };
    expect(damageOf(game, boss, { damage: 8 })).toBe(16);
  });
});
