import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { createFences } from '../../../../src/sim/hazards/fences.js';
import { overStakes } from '../../../../src/sim/brains/enemy/stakes.js';
import { heapGame, heapRoad, play } from '../../../support/heap-road.js';

const AT = 340;
let road;

beforeAll(() => {
  road = heapRoad();
});

afterAll(() => road.leave());

function beyondStakes(kind) {
  const { game, raiders } = heapGame({
    x: road.at(AT - 60),
    raiders: [['knife', road.at(AT + 60)]],
  });
  const [fence] = createFences([{ x: road.at(AT), y: game.player.y, ...kind }]);
  game.fences = [{ ...fence, ...kind }];

  return { game, raider: raiders[0] };
}

describe('a raider with stakes of his own side in his way', () => {
  it('hops over them to the hero', () => {
    const { game, raider } = beyondStakes({ ownFloor: true });
    let above = 0;
    play(game, 300, () => {
      if (Math.abs(raider.x - road.at(AT)) < 8) {
        above = Math.max(above, game.player.y - raider.y);
      }

      return raider.x < road.at(AT - 12) && !raider.airborne;
    });

    expect(raider.x).toBeLessThan(road.at(AT - 12));
    expect(above).toBeGreaterThan(30);
  });

  it('is held by thorns that shut the road at every height', () => {
    const { game, raider } = beyondStakes({});
    play(game, 300);

    expect(raider.x).toBeGreaterThan(road.at(AT));
  });

  it('hops only as he walks at them, and never at broken ones', () => {
    const { game, raider } = beyondStakes({ ownFloor: true });
    Object.assign(raider, { x: road.at(AT + 16), facing: -1, walkDirection: 1, state: 'idle' });
    expect(overStakes(game, raider)).toBe(false);

    raider.state = 'walk';
    game.fences[0].hits = 3;
    expect(overStakes(game, raider)).toBe(false);

    game.fences[0].hits = 0;
    expect(overStakes(game, raider)).toBe(true);
  });
});
