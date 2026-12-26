import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { GROUND_Y, RENDER_SCALE } from '../../../src/config.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { groundAt } from '../../../src/data/missions/terrain.js';
import { PROP_SPRITES } from '../../../src/data/prop-sprites.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const PROPS = fileURLToPath(new URL('../../../assets/sprites/props/', import.meta.url));
// columns of the door's picture: where the doorway's far pillar ends and the window's frame begins
const PILLAR_RIGHT = 145;
const WINDOW_LEFT = 169;

const mission = MISSIONS.find((road) => road.theme === 'neakPean');
const door = mission.props.at(-1);
const sprite = PROP_SPRITES.neakPeanDoor;
const leftEdge = door.x - sprite.feetX / RENDER_SCALE;

describe("Neak Pean's gate pavilion", () => {
  it('closes the road with its own picture and keeps a twin turned round', () => {
    expect(door.kind).toBe('neakPeanDoor');
    expect(sprite.file).toBe('doors/neak-pean.png');

    const closing = readPngAlpha(join(PROPS, sprite.file));
    const opening = readPngAlpha(join(PROPS, PROP_SPRITES.neakPeanDoorOut.file));
    const turned = (x, y) => opening.alpha(closing.width - 1 - x, y);

    expect(opening.width).toBe(closing.width);
    for (let x = 0; x < closing.width; x += 8) {
      for (let y = 0; y < closing.height; y += 8) {
        expect(turned(x, y)).toBe(closing.alpha(x, y));
      }
    }
  });

  it("stands on the Island's last step, level from its stair's foot to the road's end", () => {
    expect(door.y).toBe(GROUND_Y - 32);
    for (let x = Math.ceil(leftEdge); x < mission.length; x++) {
      expect(groundAt(mission.terrain, x), `column ${x}`).toBe(door.y);
    }
  });

  it("shows its whole height under the screen's top, and leaves its window past the edge", () => {
    expect(door.y - sprite.feetY / RENDER_SCALE).toBeGreaterThanOrEqual(0);
    expect(sprite.paintedRight).toBeGreaterThan(PILLAR_RIGHT);
    expect(sprite.paintedRight).toBeLessThan(WINDOW_LEFT);
  });

  it('opens on the door Beng Mealea ended at, turned round', () => {
    expect(mission.entry).toBe('bengMealeaDoorOut');
    expect(mission.props[0].kind).toBe('bengMealeaDoorOut');
  });
});
