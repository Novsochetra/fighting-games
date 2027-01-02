import { describe, expect, it } from 'vitest';

import { PICKED_AT_FIRST } from '../../../../../dev/tour/src/editor/object-kinds.js';
import { sceneObjects } from '../../../../../dev/tour/src/editor/scene-objects.js';
import { layoutMission } from '../../../../../src/data/missions/layout.js';
import { MISSION_SPECS, MISSIONS } from '../../../../../src/data/missions/index.js';
import { TOWER, toppleSpec } from '../../../../support/topple-game.js';

const KOH_KER = 16;
const PHNOM_KULEN = 13;
const PIECE = { width: 12, height: 20 };

// every piece of the road's dressing loaded, each a 12×20 picture
function viewOf(mission) {
  const names = mission.zones.flatMap((zone) => zone.tiles?.dress.map((dress) => dress.name) ?? []);
  const dress = Object.fromEntries(
    names.map((name) => [name, { ready: true, image: PIECE, frames: [] }]),
  );

  return {
    backdrops: { [mission.theme]: { tiles: { dress, decks: {} } } },
    lakeSheets: { ready: {}, images: {} },
  };
}

function things(picks = PICKED_AT_FIRST) {
  const mission = MISSIONS[KOH_KER];

  return sceneObjects({
    spec: MISSION_SPECS[KOH_KER],
    mission,
    view: viewOf(mission),
    picks: new Set(picks),
  });
}

describe("the things of Koh Ker's scene the editor can pick", () => {
  it('finds each piece of dressing where its zone writes it, centred on its spot', () => {
    const found = things(['dress']);
    const { zones } = MISSIONS[KOH_KER];

    expect(found.length).toBeGreaterThan(300);
    for (const piece of found) {
      const offset = MISSION_SPECS[KOH_KER].zones[piece.ref.zone].dress[piece.ref.index][0];
      expect(piece.box.left + PIECE.width / 2).toBe(zones[piece.ref.zone].left + offset);
    }
  });

  it("names each cover's picture as the cover, and each deck, jar and fence by its zone's list", () => {
    const found = things();
    const lists = new Set(found.map((piece) => piece.ref.list));
    const jar = found.find((piece) => piece.ref.list === 'breakables');
    const zone = MISSIONS[KOH_KER].zones[jar.ref.zone];
    const [offset] = MISSION_SPECS[KOH_KER].zones[jar.ref.zone].breakables[jar.ref.index];

    expect([...lists].sort()).toEqual(['breakables', 'covers', 'dress', 'fences', 'platforms']);
    expect(jar.box.left).toBeLessThan(zone.left + offset);
    expect(jar.box.left + jar.box.width).toBeGreaterThan(zone.left + offset);
  });

  it('boxes a hollow as the air under its ground, down to the screen’s foot or its floor', () => {
    const [zone] = MISSIONS[KOH_KER].zones;
    const hollows = [
      { from: 316, to: 364, bottom: 160, floor: 240 },
      { from: 380, to: 396, bottom: 152, floor: 184 },
    ];
    const mission = {
      ...MISSIONS[KOH_KER],
      zones: [{ ...zone, tiles: { ...zone.tiles, blocks: [], backs: [], dress: [], hollows } }],
      terrain: { ...MISSIONS[KOH_KER].terrain, platforms: [] },
      breakables: [],
      fences: [],
    };
    const spec = {
      zones: [
        {
          hollows: [
            [16, 64, 24],
            [80, 96, 32, 0],
          ],
        },
      ],
    };
    const found = sceneObjects({
      spec,
      mission,
      view: viewOf(mission),
      picks: new Set(['hollows']),
    });

    expect(found.map(({ box }) => box)).toEqual([
      { left: 316, top: 160, width: 48, height: 56 },
      { left: 380, top: 152, width: 16, height: 32 },
    ]);
  });

  it('picks walls only when asked, as they stand behind everything', () => {
    expect(things().some((piece) => piece.ref.list === 'backs')).toBe(false);
    expect(things(['backs']).length).toBeGreaterThan(0);
  });
});

describe("the things of Preah Khan's scene the editor can pick", () => {
  it('boxes a fence with a look of its own by that look, and names it so', () => {
    const at = MISSIONS.findIndex(({ theme }) => theme === 'preahKhan');
    const view = { backdrops: {}, lakeSheets: { ready: {}, images: {} } };
    const [gate, barricade] = sceneObjects({
      spec: MISSION_SPECS[at],
      mission: MISSIONS[at],
      view,
      picks: new Set(['fences']),
    });
    const { x, y } = MISSIONS[at].fences[0];

    expect(gate).toMatchObject({ name: 'gate', box: { left: x - 68, top: y - 71, width: 150 } });
    expect(barricade.name).toBe('fence');
  });
});

describe("the things of Phnom Kulen's scene the editor can pick", () => {
  it('boxes a fence of a finer sheet as large as the road shows it, read at its own pixels', () => {
    const [first, ...rest] = MISSION_SPECS[PHNOM_KULEN].zones;
    const fenced = { ...first, fences: [200, 420] };
    const spec = { ...MISSION_SPECS[PHNOM_KULEN], zones: [fenced, ...rest] };
    const mission = layoutMission(spec, PHNOM_KULEN);
    const image = { width: 240, height: 84 };
    const view = {
      backdrops: {},
      lakeSheets: { ready: { kulenFence: true }, images: { kulenFence: image } },
    };
    const fences = sceneObjects({ spec, mission, view, picks: new Set(['fences']) });

    expect(fences).toHaveLength(2);
    fences.forEach(({ box, mask }, index) => {
      const { x, y } = mission.fences[index];
      expect(box).toEqual({ left: x - 20, top: y - 41, width: 40, height: 42 });
      expect(mask).toMatchObject({ image, sx: 0, density: 2 });
    });
  });
});

describe('a thing to fell in the scene', () => {
  const art = { frame: [214, 198], foot: [54, 152], piece: { ready: true, image: {} } };
  const pick = (topple) => {
    const spec = toppleSpec({ topples: [topple] });
    const mission = layoutMission(spec, 0);
    const view = { ...viewOf(mission), backdrops: { pineRidge: { topples: { tower: art } } } };
    const [found] = sceneObjects({ spec, mission, view, picks: new Set(['topples']) });

    return { found, left: mission.zones[0].left };
  };

  it('is picked where its first frame stands, by its look, turned round if it falls left', () => {
    const { found, left } = pick(TOWER);

    expect(found.name).toBe('tower');
    expect(found.box).toEqual({
      left: left + TOWER.at - 54,
      top: 136 - 152,
      width: 214,
      height: 198,
    });
    expect(pick({ ...TOWER, direction: -1 }).found.box.left).toBe(left + TOWER.at - 214 + 54);
  });

  it('is nothing where the road has no picture of it', () => {
    expect(pick({ ...TOWER, look: 'unpainted' }).found).toBeUndefined();
  });
});
