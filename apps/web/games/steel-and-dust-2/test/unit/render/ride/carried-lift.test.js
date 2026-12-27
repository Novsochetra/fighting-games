import { describe, expect, it } from 'vitest';
import { layoutMission } from '../../../../src/data/missions/layout.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawExits } from '../../../../src/render/ride/exits.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const lift = (more) => ({ kind: 'lift', at: 200, width: 80, ride: 200, art: 'hoist', ...more });

// two lifts one after another, the first carrying on as the second
function roadOf(carriesOn) {
  const zone = { screens: 1, waves: [['grunt']] };

  return layoutMission(
    {
      name: 'Test Road',
      theme: 'pineRidge',
      boss: 'khan',
      reinforcements: ['grunt'],
      crates: [],
      endWall: 'poolDoor',
      zones: [
        { ...zone, exit: lift({ carriesOn }) },
        { ...zone, exit: lift() },
        { boss: 'khan', label: 'Camp' },
      ],
    },
    0,
  );
}

function hoistsDrawn(mission, { zoneIndex, atZone }) {
  const { context, log } = createRecordingContext(null);
  const image = { recordingId: () => 'hoist', width: 80, height: 60 };
  const rides = { hoist: { carrier: { picture: { image, ready: true }, frames: [], top: 0 } } };
  const stage = { zoneIndex, exit: null };
  const game = { terrain: mission.terrain, tickCount: 0, stage, missionIndex: 0 };
  const cameraX = mission.zones[atZone].exit.x - 100;
  drawExits(createPainter(context), { game, mission, backdrop: { rides }, cameraX });

  return log.filter((call) => call.startsWith('drawImage(hoist')).length;
}

describe('a lift that carries on from the zone it lands in', () => {
  it('stands at its own zone, and never at the next before it has come there', () => {
    const road = roadOf(true);

    expect(hoistsDrawn(road, { zoneIndex: 0, atZone: 0 })).toBe(1);
    expect(hoistsDrawn(road, { zoneIndex: 0, atZone: 1 })).toBe(0);
    expect(hoistsDrawn(road, { zoneIndex: 1, atZone: 1 })).toBe(1);
  });

  it('is two lifts, each at its own zone from the start, where it does not', () => {
    expect(hoistsDrawn(roadOf(false), { zoneIndex: 0, atZone: 1 })).toBe(1);
  });
});
