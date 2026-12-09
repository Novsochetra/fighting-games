import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { beltLength } from '../../../src/data/conveyors.js';
import { MAP_KIT } from '../../../dev/map-editor/src/map-kit.js';
import { MAPS } from '../../../dev/map-editor/src/maps.js';

const floorAt = () => GROUND_Y;

describe("the editor's kit for Steel & Dust", () => {
  it('lists every map the game plays, each with the file it is saved to', () => {
    expect(MAPS.map((entry) => entry.file)).toEqual(
      MAPS.map((entry, i) => `${String(i + 1).padStart(2, '0')}-${entry.file.slice(3)}`),
    );
    expect(MAPS.every((entry) => entry.map.kit === MAP_KIT.id)).toBe(true);
  });

  it('has a kind, on its own layer, for each kind the layers hold', () => {
    for (const [layer, { kinds = [] }] of Object.entries(MAP_KIT.layers)) {
      for (const kind of kinds) {
        expect(MAP_KIT.kinds[kind]?.layer, kind).toBe(layer);
      }
    }
  });

  it('stands a platform its rise over the ground, and a belt back from its mouth', () => {
    const platform = {
      kind: 'platform',
      x: 100,
      props: { width: 80, rise: 30, material: 'planks' },
    };
    const belt = { kind: 'conveyor', x: 500, props: { segments: 2, direction: -1 } };

    expect(MAP_KIT.kinds.platform.box(platform, floorAt)).toEqual({
      x: 100,
      y: GROUND_Y - 30,
      width: 80,
      height: 6,
    });
    expect(MAP_KIT.kinds.conveyor.box(belt, floorAt)).toMatchObject({
      x: 500,
      width: beltLength(2),
    });
  });

  it('makes new pieces the game can read', () => {
    for (const [kind, { create }] of Object.entries(MAP_KIT.kinds)) {
      const item = { kind, x: 0, ...create?.() };
      expect(MAP_KIT.kinds[kind].box?.(item, floorAt) ?? item, kind).toBeTruthy();
    }
  });

  it('plays a map from a spot of its road', () => {
    expect(MAP_KIT.playAddress({ index: 3 }, 1200)).toBe('../../index.html?map-start=3:1200');
  });
});
