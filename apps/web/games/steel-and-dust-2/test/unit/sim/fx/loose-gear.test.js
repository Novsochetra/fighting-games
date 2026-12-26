import { describe, expect, it } from 'vitest';
import { PROW_RAIDERS } from '../../../../src/data/enemies/types/prow-raiders.js';
import { GEAR_PIECES } from '../../../../src/data/gear-pieces.js';
import { dropGear, stepGear } from '../../../../src/sim/fx/loose-gear.js';
import { createGallopGame } from '../../../support/gallop-game.js';

const DECK = 184;
const LAKE = 196;
const { drops: pieces } = PROW_RAIDERS.prow;

function fallen({ along, y, direction = 1 }) {
  const game = createGallopGame();
  const sounds = [];
  game.io.sfx = (sound) => sounds.push(sound);
  const [raft] = game.boats;
  const bearer = { x: raft.x + along, y, facing: 1, def: { sprite: 'prow' } };
  dropGear(game, { bearer, direction, pieces });
  const gear = game.effects.filter(({ kind }) => kind === 'gear');
  for (let tick = 0; tick < 200; tick++) {
    gear.forEach((piece) => stepGear(game, piece));
  }

  return { gear, sounds, game };
}

describe('what a Prow Bearer lets go of for good', () => {
  it('comes to rest where he stood', () => {
    const { gear, sounds } = fallen({ along: 60, y: DECK });

    expect(gear.map(({ y }) => y)).toEqual([DECK, DECK]);
    expect(sounds).toEqual(expect.arrayContaining(['boardClap', 'boardKnock']));
  });

  it('stops turning as its lowest corner strikes, and never goes through the ground', () => {
    const game = createGallopGame();
    const [raft] = game.boats;
    const bearer = { x: raft.x + 60, y: DECK, facing: 1, def: { sprite: 'prow' } };
    const gear = dropGear(game, { bearer, direction: 1, pieces });
    const under = gear.map(() => 0);
    for (let tick = 0; tick < 120; tick++) {
      gear.forEach((piece, i) => {
        stepGear(game, piece);
        const { hub, lows } = GEAR_PIECES[piece.piece];
        // the drawings it only lies in stand on the foot of their frame
        const corner = piece.y - hub + (lows[piece.frame] ?? hub);
        under[i] = Math.max(under[i], corner - DECK);
      });
    }

    expect(gear.every(({ landed }) => landed)).toBe(true);
    expect(Math.max(...under)).toBeLessThanOrEqual(2);
  });

  it('comes down on the deck from one beaten in the air, and never lies in the air itself', () => {
    const { gear } = fallen({ along: 60, y: DECK - 40 });

    expect(gear.map(({ y }) => y)).toEqual([DECK, DECK]);
  });

  it('floats where it went over the side, with a splash and no dust', () => {
    const { gear, sounds, game } = fallen({ along: 330, y: DECK });

    expect(gear.map(({ y }) => y)).toEqual([LAKE, LAKE]);
    expect(sounds).toEqual(['splash', 'splash']);
    expect(game.particles).toEqual([]);
  });

  it('lies still on its own deck as a raft goes by behind it', () => {
    const { gear, game } = fallen({ along: 60, y: DECK - 40 });
    game.terrain.platforms.push({ x: 1800, y: 178, width: 300 });
    gear.forEach((piece) => stepGear(game, piece));

    expect(gear.map(({ y }) => y)).toEqual([DECK, DECK]);
  });

  it('goes into the lake when the raft it lies on sinks', () => {
    const game = createGallopGame();
    const deck = { x: 2240, y: 178, width: 220 };
    game.terrain.platforms.push(deck);
    const bearer = { x: 2345, y: 178, facing: 1, def: { sprite: 'prow' } };
    dropGear(game, { bearer, direction: 1, pieces });
    const gear = game.effects.filter(({ kind }) => kind === 'gear');
    const step = (count) => {
      for (let tick = 0; tick < count; tick++) {
        gear.forEach((piece) => stepGear(game, piece));
      }
    };
    step(150);
    expect(gear.map(({ y }) => y)).toContain(178);
    game.terrain.platforms = game.terrain.platforms.filter((one) => one !== deck);
    step(1);
    expect(Math.max(...gear.map(({ y }) => y))).toBeLessThan(LAKE + 1);
    expect(gear.some(({ y }) => y < LAKE - 10)).toBe(true);
    step(40);
    expect(gear.map(({ y }) => y)).toEqual([LAKE, LAKE]);
  });
});
