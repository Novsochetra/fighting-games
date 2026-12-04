import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { RENDER_SCALE, VIEW_WIDTH } from '../../../src/config.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { doorwayOf } from '../../../src/data/missions/props-layout.js';
import { PROP_SPRITES } from '../../../src/data/prop-sprites.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const PROPS = fileURLToPath(new URL('../../../assets/sprites/props/', import.meta.url));

const leftEdge = ({ kind, x }) => x - PROP_SPRITES[kind].feetX / RENDER_SCALE;

describe("a road's way out and way in", () => {
  it('opens every road after the first on the door the road before closes with, turned round', () => {
    for (const [i, mission] of MISSIONS.entries()) {
      const before = MISSIONS[i - 1]?.endWall;
      expect(mission.entry).toBe(before && `${before}Out`);
    }
  });

  it('turns no door round after the last road, with no road after it to open', () => {
    expect(PROP_SPRITES[`${MISSIONS.at(-1).endWall}Out`]).toBeUndefined();
  });

  for (const mission of MISSIONS) {
    const door = mission.props.at(-1);

    it(`sets ${mission.name}'s door with its steps rising to its doorway's sill`, () => {
      const { doorway } = mission.wayOut;
      const { foot, head, rise } = doorway.steps;
      expect(doorway.wall).toBe(door);
      expect(foot).toBeGreaterThanOrEqual(leftEdge(door));
      expect(foot).toBeLessThan(head);
      expect(head).toBeLessThanOrEqual(doorway.left);
      expect(rise).toBeGreaterThan(0);
      expect(door.y - rise).toBe(doorway.opening.y + doorway.opening.height);
    });
  }

  for (const mission of MISSIONS.slice(0, -1)) {
    it(`turns ${mission.name}'s door round for the next road, its steps coming down on the right`, () => {
      const { wayIn } = MISSIONS[mission.index + 1];
      const { foot, head, rise } = wayIn.steps;
      expect(head).toBeLessThan(foot);
      expect(wayIn.right).toBeLessThanOrEqual(head);
      expect(rise).toBe(mission.wayOut.doorway.steps.rise);
    });
  }

  for (const mission of MISSIONS) {
    const wall = mission.props.at(-1);

    it(`stands ${mission.name}'s closing wall whole on its last screen, its paint to the edge`, () => {
      const { width, paintedRight, feetX } = PROP_SPRITES[wall.kind];
      expect(leftEdge(wall)).toBeGreaterThan(mission.length - VIEW_WIDTH);
      expect(wall.x + (paintedRight - feetX) / RENDER_SCALE).toBe(mission.length);
      expect(wall.x + (width - feetX) / RENDER_SCALE).toBeLessThanOrEqual(mission.length + 6);
    });
  }

  for (const [kind, sprite] of Object.entries(PROP_SPRITES)) {
    it(`gives the ${kind} sprite its own width and a doorway`, () => {
      const png = readPngAlpha(join(PROPS, sprite.file));
      const painted = (x) => Array.from({ length: png.height }, (_, y) => png.alpha(x, y) > 40);
      expect(png.width).toBe(sprite.width);
      expect(painted(sprite.paintedRight - 1).some(Boolean)).toBe(true);
      expect(sprite.paintedRight === png.width || !painted(sprite.paintedRight).some(Boolean)).toBe(
        true,
      );

      const [left, top, right, bottom] = sprite.doorway.opening;
      expect(0 < left && left < right && right < sprite.width).toBe(true);
      expect(top < bottom && bottom <= sprite.width * 2).toBe(true);
    });
  }

  it("sets a door's black hole and its steps on the road where the door stands", () => {
    const { feetX, feetY, doorway } = PROP_SPRITES.bayonDoor;
    const [left, top, right, bottom] = doorway.opening;
    const [foot, head] = doorway.steps;
    const edge = 100 - feetX / 2;
    const door = doorwayOf({ kind: 'bayonDoor', x: 100, y: 180 });
    const opening = {
      x: edge + left / 2,
      y: 180 - feetY / 2 + top / 2,
      width: (right - left) / 2,
      height: (bottom - top) / 2,
    };
    expect(door).toMatchObject({ left: opening.x, opening });
    expect(door.steps).toEqual({
      foot: edge + foot / 2,
      head: edge + head / 2,
      rise: (feetY - bottom) / 2,
    });
  });
});
