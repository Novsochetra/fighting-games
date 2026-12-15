import { describe, expect, it } from 'vitest';

import { PICKED_AT_FIRST } from '../../../../../dev/tour/src/editor/object-kinds.js';
import { sceneObjects } from '../../../../../dev/tour/src/editor/scene-objects.js';
import { MISSION_SPECS, MISSIONS } from '../../../../../src/data/missions/index.js';

const KOH_KER = 16;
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

  it('picks walls only when asked, as they stand behind everything', () => {
    expect(things().some((piece) => piece.ref.list === 'backs')).toBe(false);
    expect(things(['backs']).length).toBeGreaterThan(0);
  });
});
