import { describe, expect, it } from 'vitest';

import { createEditSession } from '../../../../../dev/tour/src/editor/edit-session.js';
import { createEditor } from '../../../../../dev/tour/src/editor/editor.js';
import { piecesIn } from '../../../../../dev/tour/src/editor/pieces-in.js';
import { MISSION_SPECS, MISSIONS } from '../../../../../src/data/missions/index.js';

const KOH_KER = 16;
const PIECE = { width: 12, height: 20 };
const mission = MISSIONS[KOH_KER];
const [zone] = mission.zones;

function editor() {
  const dress = Object.fromEntries(
    zone.tiles.dress.map(({ name }) => [name, { ready: true, image: PIECE, frames: [] }]),
  );
  const view = {
    backdrops: { [mission.theme]: { tiles: { dress, decks: {} } } },
    lakeSheets: { ready: {}, images: {} },
  };
  const live = { handle: { view: () => view }, game: { missionIndex: KOH_KER, camera: { x: 0 } } };

  return createEditor({ doc: null, live, session: createEditSession({ ...MISSION_SPECS }) });
}

describe('the pieces of a scene in a box', () => {
  it('names each one there by its zone, its name and the x its zone writes', () => {
    const [x, name] = MISSION_SPECS[KOH_KER].zones[0].dress[0];
    const lines = piecesIn(editor(), { left: zone.left + x - 2, top: 0, width: 4, height: 216 });

    expect(lines.some((line) => line.startsWith(`${zone.label} · ${name} · x ${x}`))).toBe(true);
  });

  it('names none off the road, and no more than a dozen of many', () => {
    const everywhere = { left: 0, top: -500, width: mission.length, height: 1000 };

    expect(piecesIn(editor(), { left: -900, top: 0, width: 5, height: 5 })).toEqual([]);
    expect(piecesIn(editor(), everywhere)).toHaveLength(12);
  });
});
