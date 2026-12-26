import { describe, expect, it } from 'vitest';
import { playHitSound, playUltStrike } from '../../../src/sim/combat/hit-sound.js';
import { swingKey } from '../../../src/sim/combat/sounds.js';

function gameWith(heroState, heroId = 'moss') {
  const played = [];
  const game = {
    settings: { hero: heroId },
    player: { state: heroState },
    combo: { count: 0 },
    io: { sfx: (key, big) => played.push({ key, big }) },
  };

  return { game, played };
}

const hero = { side: 'player', weapon: { id: 'fists' } };
const summon = { side: 'player', weapon: { id: 'sword' } };
const raider = { side: 'enemy', weapon: { id: 'knife' } };
const hitBy = (attacker) => ({ attacker, x: 100 });

describe('playHitSound', () => {
  it("plays the hero's weapon hit outside the ultimate", () => {
    const { game, played } = gameWith('attack');
    playHitSound(game, hitBy(hero), 4);
    playHitSound(game, hitBy(summon), 12);
    expect(played).toEqual([
      { key: 'blunt', big: false },
      { key: 'blade', big: true },
    ]);
  });

  it('sounds as his iron staff does for a hero with a weapon of his own, not as the sword', () => {
    const { game, played } = gameWith('attack', 'thundermaster');
    game.player.side = 'player';
    game.player.weapon = { id: 'sword' };
    playHitSound(game, hitBy(game.player), 4);
    playHitSound(game, hitBy(summon), 4);
    expect(played.map(({ key }) => key)).toEqual(['blunt', 'blade']);
    expect(swingKey(game, game.player, { damage: 7 })).toBe('swingSpear');
  });

  it("bursts every blow on the hero's side during the ultimate, the summons' too", () => {
    const { game, played } = gameWith('ult');
    playHitSound(game, hitBy(hero), 4);
    playHitSound(game, hitBy(summon), 12);
    expect(played).toEqual([
      { key: 'ultHit', big: false },
      { key: 'ultHit', big: true },
    ]);
  });

  it("keeps a raider's own hit sound while the hero's ultimate runs", () => {
    const { game, played } = gameWith('ult');
    playHitSound(game, hitBy(raider), 4);
    expect(played).toEqual([{ key: 'blade', big: false }]);
  });

  it('playUltStrike bursts a thrown blow, big for a heavy one, landed or not', () => {
    const { game, played } = gameWith('ult');
    playUltStrike(game, { hitstop: 3 }, 50);
    playUltStrike(game, { hitstop: 14 }, 60);
    expect(played).toEqual([
      { key: 'ultHit', big: false },
      { key: 'ultHit', big: true },
    ]);
  });
});
