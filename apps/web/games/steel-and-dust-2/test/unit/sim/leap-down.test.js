import { describe, expect, it } from 'vitest';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { strikeAsHeLands } from '../../../src/sim/hazards/leap-down.js';
import { besideHero, standing } from '../../support/river-crew.js';

const HERO = 640;

// one who comes down out of hiding beside a hero whom so many others strike at
function landing(striking) {
  const scene = standing('causeway', HERO);
  const [raider, ...others] = besideHero(scene, HERO, [
    ['diver', 20],
    ['poler', -40],
    ['oarsman', 50],
  ]);
  Object.assign(raider, { state: 'air', airborne: false, dropping: true });
  others.slice(0, striking).forEach((other) => startMove(scene.game, other, other.def.attackMove));

  return { game: scene.game, raider };
}

describe('a raider of the crew who lands out of a leap', () => {
  it('strikes the spot he lands on', () => {
    const { game, raider } = landing(1);

    expect(strikeAsHeLands(game, raider)).toBe(true);
    expect(raider.move?.id).toBe('dropSlam');
  });

  it('only lands while two others strike', () => {
    const { game, raider } = landing(2);

    expect(strikeAsHeLands(game, raider)).toBe(true);
    expect(raider).toMatchObject({ dropping: false });
    expect(raider.state).not.toBe('attack');
  });
});
