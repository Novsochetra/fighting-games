import { describe, expect, it } from 'vitest';
import { leaps, THROWS_AT } from '../../../../src/data/backdrops/neak-pean-leaps.js';
import { CONDUIT_EXIT } from '../../../../src/data/missions/specs/25-neak-pean-exits.js';
import { stepGifts } from '../../../../src/sim/stage/ride-gifts.js';
import { updateLoot } from '../../../../src/sim/items/loot.js';
import { createPlayingGame } from '../../../support/test-game.js';

// the raft over level ground, its heroes out of the way
function raftOf(game) {
  const { player } = game;
  game.loot = [];

  const width = CONDUIT_EXIT.width;
  const carrier = { x: player.x + 40, width };
  game.arena = { left: carrier.x, right: carrier.x + width };

  return { ...CONDUIT_EXIT, carrier, time: 0, to: { floor: player.y } };
}

function thrown(gift) {
  const game = createPlayingGame();
  const ride = raftOf(game);
  const pieces = [];
  for (ride.time = gift.at; ride.time < gift.at + 110; ride.time++) {
    stepGifts(game, ride);
    updateLoot(game);
    pieces.push(...(ride.time === gift.at ? game.loot : []));
  }

  return { game, ride, pieces };
}

describe('what the carp throw aboard the raft', () => {
  it.each(CONDUIT_EXIT.gifts)('comes down on the deck: tick $at', (gift) => {
    const { ride, pieces } = thrown(gift);
    const { x, width } = ride.carrier;

    expect(pieces).toHaveLength(gift.pieces.length);
    for (const piece of pieces) {
      expect(piece.x).toBeGreaterThan(x + 6);
      expect(piece.x).toBeLessThan(x + width - 6);
      expect(piece.y).toBe(ride.to.floor);
    }
  });

  it('spreads over the deck, so a hero has to go after it', () => {
    const { pieces } = thrown(CONDUIT_EXIT.gifts[0]);
    const spots = pieces.map(({ x }) => x);

    expect(Math.max(...spots) - Math.min(...spots)).toBeGreaterThan(30);
  });

  it('is thrown once, on its own tick', () => {
    const game = createPlayingGame();
    const ride = raftOf(game);
    for (ride.time = 0; ride.time < CONDUIT_EXIT.gifts[1].at; ride.time++) {
      stepGifts(game, ride);
    }

    expect(game.loot).toHaveLength(CONDUIT_EXIT.gifts[0].pieces.length);
  });

  it('has a leap of the carp for every gift, that throws it on that tick', () => {
    const carp = leaps({}, {}).filter(({ name }) => name.includes('np-carp'));

    expect(carp.map(({ ticks }) => ticks[0] + THROWS_AT)).toEqual(
      CONDUIT_EXIT.gifts.map(({ at }) => at),
    );
  });

  it("lets one of the False Naga's drones by between them, that throws nothing", () => {
    const others = leaps({}, {}).filter(({ name }) => !name.includes('np-carp'));

    expect(others.map(({ name }) => name)).toEqual(['ride/np-drone-back-7']);
    expect(CONDUIT_EXIT.gifts.filter(({ at }) => at === others[0].ticks[0] + THROWS_AT)).toEqual(
      [],
    );
  });
});
