import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { fxLength } from '../../../src/data/fx-sprites.js';
import { addBurst, updateBurst } from '../../../src/sim/summons/bursts.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { buildTerrain } from '../../support/terrain-game.js';

const UP = 27;

function flying({ direction, terrain = { heights: null } }) {
  const game = { summons: [], terrain };
  addBurst(game, {
    sprite: 'angkorSweep',
    x: 200,
    y: GROUND_Y - UP,
    direction,
    flight: { speed: 14, ticks: 5, up: UP },
  });
  const [burst] = game.summons;
  const tick = () => {
    burst.time++;
    updateBurst(game, burst);
  };

  return { burst, tick };
}

describe('a burst that flies along the road', () => {
  it.each([1, -1])(
    'flies on the way it faces, %i, held whole, then plays out where it is',
    (direction) => {
      const { burst, tick } = flying({ direction });
      const held = new Set();
      for (let i = 0; i < 5; i++) {
        tick();
        held.add(burst.time);
      }

      expect(burst.x).toBe(200 + direction * 70);
      expect(held.size).toBe(1);
      expect(burst.done).toBe(false);
      for (let i = 0; i < fxLength('angkorSweep'); i++) {
        tick();
      }

      expect(burst.done).toBe(true);
      expect(burst.x).toBe(200 + direction * 70);
    },
  );

  it('keeps its height over the road as the road climbs', () => {
    const terrain = buildTerrain({
      ground: [
        [200, 0],
        [260, 20],
      ],
    });
    const { burst, tick } = flying({ direction: 1, terrain });
    for (let i = 0; i < 5; i++) {
      tick();
      expect(burst.y).toBe(groundAt(terrain, burst.x) - UP);
    }
  });
});
