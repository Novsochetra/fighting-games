import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { GROUND_Y, RENDER_SCALE, VIEW_WIDTH } from '../../../src/config.js';
import { WALL_DEBRIS } from '../../../src/art/wall-debris.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { doorwayOf, propsShown } from '../../../src/data/missions/props-layout.js';
import { groundAt } from '../../../src/data/missions/terrain.js';
import { DOOR_SPRITES } from '../../../src/data/door-sprites.js';
import { PROP_SPRITES } from '../../../src/data/prop-sprites.js';
import { readPngAlpha } from '../../support/png-alpha.js';
import { pngSize } from '../../support/png-size.js';

const PROPS = fileURLToPath(new URL('../../../assets/sprites/props/', import.meta.url));

const leftEdge = ({ kind, x }) => x - PROP_SPRITES[kind].feetX / RENDER_SCALE;

describe("a road's way out and way in", () => {
  // Preah Vihear ends in open air at the cliff's edge, so Koh Ker opens on a building of its own; the
  // new road to Banteay Srei starts in a village, at the village's gate
  const OWN_ENTRY = {
    kohKer: 'kohKerEntryDoorOut',
    banteaySreiDawn: 'banteaySreiVillageDoorOut',
  };

  it("opens every road of the first game on its own door turned round, a sequel's on the last road's way out", () => {
    for (const [i, mission] of MISSIONS.entries()) {
      const before = MISSIONS[i - 1]?.endWall;
      const lastWayOut = PROP_SPRITES[before]?.doorway ? `${before}Out` : `${before}Broken`;
      const sequel = OWN_ENTRY[mission.theme] ?? lastWayOut;
      expect(mission.entry, mission.name).toBe(i >= 12 ? sequel : `${mission.endWall}Out`);
    }
  });

  const doors = MISSIONS.filter((mission) => mission.wayOut.standsOpen);
  const gates = MISSIONS.filter((mission) => !mission.wayOut.standsOpen);

  it('closes every road on a door but the Tonle Sap, Ta Prohm and Preah Vihear, which close on a gate or the cliff edge', () => {
    expect(gates.map((mission) => mission.theme)).toEqual(['tonleSap', 'taProhm', 'preahVihear']);
  });

  for (const mission of doors) {
    const door = mission.props.at(-1);

    it(`sets ${mission.name}'s door with its steps rising to its doorway's sill`, () => {
      const { doorway } = mission.wayOut;
      const { foot, head, rise } = doorway.steps;
      expect(doorway).toMatchObject({ dark: true, wall: door });
      expect(foot).toBeGreaterThanOrEqual(leftEdge(door));
      expect(foot).toBeLessThan(head);
      expect(head).toBeLessThanOrEqual(doorway.left);
      expect(rise).toBeGreaterThan(0);
      expect(door.y - rise).toBe(doorway.opening.y + doorway.opening.height);
    });
  }

  for (const mission of MISSIONS.filter(({ entry }) => DOOR_SPRITES[entry])) {
    it(`turns the door ${mission.name} opens on round, its steps coming down on the right`, () => {
      const { wayIn, entry } = mission;
      const { foot, head, rise } = wayIn.steps;
      const { feetY, doorway } = PROP_SPRITES[entry];
      expect(wayIn.dark).toBe(true);
      expect(head).toBeLessThan(foot);
      expect(wayIn.right).toBeLessThanOrEqual(head);
      expect(wayIn.left).toBeGreaterThan(0);
      expect(rise).toBe((feetY - doorway.opening[3]) / RENDER_SCALE);
    });
  }

  const sequels = MISSIONS.slice(12).filter(({ entry }) => DOOR_SPRITES[entry]);

  it.each(sequels.map(({ name, entry }) => [name, entry]))(
    'sets the hero on the road where the painted base of the door %s opens on ends',
    (_name, entry) => {
      const { file, feetY, doorway } = PROP_SPRITES[entry];
      const { width, height, alpha } = readPngAlpha(join(PROPS, file));
      const row = Math.min(height, feetY) - 1;
      const baseEnd = Array.from({ length: width }, (_, x) => x).findLast((x) => alpha(x, row)) + 1;

      expect(Math.abs(doorway.steps[0] - baseEnd)).toBeLessThanOrEqual(2);
    },
  );

  for (const mission of gates) {
    const wall = mission.props.at(-1);

    it(`smashes ${mission.name}'s ${wall.kind} open over the same columns it stood on`, () => {
      const { broken, face } = mission.wayOut;
      expect(broken.kind).toBe(`${wall.kind}Broken`);
      expect(face).toBe(leftEdge(wall) + (PROP_SPRITES[wall.kind].face ?? 0) / RENDER_SCALE);
      expect(leftEdge(broken)).toBe(leftEdge(wall));
      expect(broken.y).toBe(wall.y);
      const whole = pngSize(join(PROPS, PROP_SPRITES[wall.kind].file));
      expect(pngSize(join(PROPS, PROP_SPRITES[broken.kind].file)).width).toBe(whole.width);
      expect(WALL_DEBRIS[wall.kind].length).toBeGreaterThan(0);
    });
  }

  for (const mission of MISSIONS) {
    const wall = mission.props.at(-1);

    it(`stands ${mission.name}'s closing wall on its last screen, cut by the road's end`, () => {
      const { paintedRight, feetX } = PROP_SPRITES[wall.kind];
      expect(leftEdge(wall)).toBeGreaterThan(mission.length - VIEW_WIDTH);
      expect(wall.x + (paintedRight - feetX) / RENDER_SCALE).toBe(mission.length);
      expect(mission.wayOut.doorway.right).toBeLessThan(mission.length);
    });
  }

  const hasDoorway = (kind) => kind.endsWith('Broken') || Boolean(DOOR_SPRITES[kind]);

  for (const [kind, sprite] of Object.entries(PROP_SPRITES)) {
    it(`gives the ${kind} sprite its own width${hasDoorway(kind) ? ' and a doorway' : ''}`, () => {
      const png = readPngAlpha(join(PROPS, sprite.file));
      const painted = (x) => Array.from({ length: png.height }, (_, y) => png.alpha(x, y) > 40);
      expect(png.width).toBe(sprite.width);
      const paintEnds = sprite.paintedRight + (sprite.bleed ?? 0);
      expect(painted(paintEnds - 1).some(Boolean)).toBe(true);

      if (!DOOR_SPRITES[kind]) {
        expect(paintEnds === png.width || !painted(paintEnds).some(Boolean)).toBe(true);
      }

      if (!hasDoorway(kind)) {
        expect(sprite.doorway).toBeUndefined();
        return;
      }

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
    expect(door).toMatchObject({ dark: true, left: opening.x, opening });
    expect(door.steps).toEqual({
      foot: edge + foot / 2,
      head: edge + head / 2,
      rise: (feetY - bottom) / 2,
    });
  });

  it("sets the pool tower's door, seen from the side, up its sill's step from the road", () => {
    const { feetY, doorway } = PROP_SPRITES.poolDoorBroken;
    const door = doorwayOf({ kind: 'poolDoorBroken', x: 100, y: 180 });

    expect(door).toMatchObject({ side: true, rise: (feetY - doorway.opening[3]) / RENDER_SCALE });
    expect(doorwayOf({ kind: 'pineRidgeDoorOut', x: 100, y: 180 })).toMatchObject({
      side: false,
      rise: 0,
    });
  });

  it('shows the closing gate whole until it is smashed, and the way in all along', () => {
    const mission = MISSIONS.find((road) => road.theme === 'tonleSap');
    expect(propsShown(mission, false)).toBe(mission.props);
    expect(propsShown(mission, true)).toEqual([mission.props[0], mission.wayOut.broken]);
  });

  it("shows Banteay Srei's sanctuary hall to its plinth's edge, its feet on the plinth", () => {
    const mission = MISSIONS.find((road) => road.theme === 'banteaySrei');
    const door = mission.props.at(-1);
    const plinth = mission.zones.at(-1).left + 264;

    expect(PROP_SPRITES.banteaySreiDoor.paintedRight).toBe(238);
    expect(PROP_SPRITES.bokorDoor.paintedRight).toBe(148 + 40);
    expect(leftEdge(door)).toBeGreaterThanOrEqual(plinth);
    expect(door.y).toBe(GROUND_Y - 32);
  });

  it("ends Phnom Da at its tower, its sill on the road's own top step, its plinth run past the road's end", () => {
    const mission = MISSIONS.find((road) => road.theme === 'phnomDa');
    const door = mission.props.at(-1);
    const { paintedRight, width } = PROP_SPRITES.phnomDaDoor;
    const stair = Array.from({ length: 9 }, (_, i) =>
      groundAt(mission.terrain, leftEdge(door) + 2 + i * 5),
    );

    expect(door.kind).toBe('phnomDaDoor');
    expect(leftEdge(door)).toBe(mission.length - paintedRight / RENDER_SCALE);
    expect(paintedRight).toBeGreaterThan(width - 16);
    expect(stair.at(-1)).toBe(door.y);
    expect(stair.every((y, i) => i === 0 || [0, 8].includes(stair[i - 1] - y))).toBe(true);
    expect(groundAt(mission.terrain, mission.length)).toBe(door.y);
  });

  it("opens Phnom Da on Banteay Srei's door turned round, in the flooded fields' grey light", () => {
    const mission = MISSIONS.find((road) => road.theme === 'phnomDa');
    const { file, ...grey } = PROP_SPRITES[mission.props[0].kind];
    const { file: sunny, ...turned } = PROP_SPRITES.banteaySreiDoorOut;

    expect(file).toBe('doors/banteay-srei-out-mist.png');
    expect(sunny).toBe('doors/banteay-srei-out.png');
    expect(grey).toEqual(turned);
  });

  it("opens Sambor Prei Kuk on Phnom Da's tower, standing on its base, so that the hero comes down its stair", () => {
    const mission = MISSIONS.find((road) => road.theme === 'samborPreiKuk');
    const [tower] = mission.props;
    const { steps, right } = mission.wayIn;
    const { feetY: end } = PROP_SPRITES.phnomDaDoor;
    const { feetY: base } = PROP_SPRITES.phnomDaDoorOut;

    expect(tower).toMatchObject({ kind: 'phnomDaDoorOut', y: GROUND_Y });
    expect(base - end).toBe(16 * RENDER_SCALE);
    expect(steps.rise).toBe(16.5);
    expect(steps.head).toBeGreaterThan(right);
    expect(steps.foot).toBe(steps.head + 16);
  });

  it("stands Phnom Kulen's log dam with its deck on the dam's walkway, between the way in and the wall", () => {
    const kulen = MISSIONS.find((mission) => mission.theme === 'phnomKulen');
    const dam = kulen.props.find((prop) => prop.kind === 'kulenDam');

    expect(dam.x).toBe(kulen.zones[1].left + 627);
    expect(dam.y).toBe(GROUND_Y - 24);
    expect(kulen.props[0].kind).toBe(kulen.entry);
    expect(kulen.props.at(-1).kind).toBe(kulen.endWall);
  });
});
