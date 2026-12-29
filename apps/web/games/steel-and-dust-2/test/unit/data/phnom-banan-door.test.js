import { existsSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { GROUND_Y, RENDER_SCALE } from '../../../src/config.js';
import { PAINTED_BACKDROPS } from '../../../src/data/backdrops/index.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { groundAt } from '../../../src/data/missions/terrain.js';
import { PROP_SPRITES } from '../../../src/data/prop-sprites.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const ASSETS = fileURLToPath(new URL('../../../assets/', import.meta.url));
const PROPS = join(ASSETS, 'sprites/props/');
// columns of the gate tower's picture: where the baluster window's frame ends
const WINDOW_RIGHT = 214;
// the bowl of its standing lamp, in the picture's pixels
const WICK = { x: 153, y: 210 };

const mission = MISSIONS.find((road) => road.theme === 'phnomBanan');
const door = mission.props.at(-1);
const sprite = PROP_SPRITES.phnomBananDoor;
const leftEdge = door.x - sprite.feetX / RENDER_SCALE;
const towers = mission.zones.at(-1);
const air = PAINTED_BACKDROPS.phnomBanan.scenes.towers;
const onRoad = ({ x, y }) => ({
  x: leftEdge + x / RENDER_SCALE,
  y: door.y - (sprite.feetY - y) / RENDER_SCALE,
});

describe("Phnom Banan's gate tower", () => {
  it('closes the road with its own picture and keeps a twin turned round', () => {
    expect(door.kind).toBe('phnomBananDoor');
    expect(sprite.file).toBe('doors/phnom-banan.png');

    const closing = readPngAlpha(join(PROPS, sprite.file));
    const turned = readPngAlpha(join(PROPS, PROP_SPRITES.phnomBananDoorOut.file));

    expect(turned.width).toBe(closing.width);
    for (let x = 0; x < closing.width; x += 8) {
      for (let y = 0; y < closing.height; y += 8) {
        expect(turned.alpha(closing.width - 1 - x, y)).toBe(closing.alpha(x, y));
      }
    }
  });

  it("stands on the summit's paving, level from its stair's foot to the road's end", () => {
    expect(door.y).toBe(GROUND_Y - 32);
    for (let x = Math.ceil(leftEdge); x < mission.length; x++) {
      expect(groundAt(mission.terrain, x), `column ${x}`).toBe(door.y);
    }
  });

  it("shows its whole tower and window under the screen's top", () => {
    expect(door.y - sprite.feetY / RENDER_SCALE).toBeGreaterThanOrEqual(0);
    expect(sprite.paintedRight).toBeGreaterThan(WINDOW_RIGHT);
  });

  it('leaves its doorway clear of the fire bowls', () => {
    const { opening } = mission.wayOut.doorway;
    for (const fire of mission.fires.filter(({ x }) => x >= towers.left)) {
      expect(Math.abs(fire.x - (opening.x + opening.width / 2))).toBeGreaterThan(24);
    }
  });

  it('lights its lamp over the bowl only once the boss has yielded', () => {
    const light = air.afterBoss.filter((effect) => effect.kind === 'loops').at(-1);
    const flame = light.loops.at(-1);
    const wick = onRoad(WICK);

    expect(air.ambient).not.toContain(light);
    expect(Math.abs(towers.left + flame.x - wick.x)).toBeLessThanOrEqual(1);
    expect(Math.abs(flame.foot - wick.y)).toBeLessThanOrEqual(1);
  });

  it('has every picture of its light in the road set', () => {
    const lights = air.afterBoss.filter((effect) => effect.kind === 'loops');

    for (const name of lights.flatMap(({ loops }) => loops).flatMap((loop) => loop.frames)) {
      expect(PAINTED_BACKDROPS.phnomBanan.fx).toContain(name);
      expect(existsSync(join(ASSETS, `backdrops/phnom-banan/fx/${name}.png`)), name).toBe(true);
    }
  });
});

describe('the door Phnom Banan opens on', () => {
  it("is Banteay Chhmar's turned round, the last thing the hero went into", () => {
    expect(mission.props[0].kind).toBe('banteayChhmarDoorOut');
  });
});
