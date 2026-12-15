import { describe, expect, it } from 'vitest';
import { PAINTED_THEMES } from '../../../../src/art/painted-themes/index.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawExits } from '../../../../src/render/ride/exits.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const mission = MISSIONS.find((road) => road.theme === 'banteaySrei');
const CRACK = `fillStyle=${PAINTED_THEMES.banteaySrei.ride.crack}`;
const wall = mission.zones.findIndex((zone) => zone.exit?.kind === 'fall');
const hoist = mission.zones.findIndex((zone) => zone.exit?.kind === 'lift');
const rides = {
  bsFall: { cracked: true, carrier: { frames: [] } },
  bsHoist: { cracked: true, carrier: { frames: [] } },
};

function cracksDrawn(stage, zoneIndex) {
  const { context, log } = createRecordingContext(null);
  const game = { terrain: mission.terrain, tickCount: 0, stage, missionIndex: mission.index };
  const cameraX = mission.zones[zoneIndex].exit.x - 100;
  drawExits(createPainter(context), { game, mission, backdrop: { rides }, cameraX });

  return log.filter((call) => call === CRACK).length;
}

describe('a floor that will give way, at its exit', () => {
  it('shows its cracks while the heroes walk up to it and while it shakes under them', () => {
    const brace = mission.zones[wall].exit.brace;

    expect(cracksDrawn({ zoneIndex: wall, exit: null }, wall)).toBeGreaterThan(0);
    expect(
      cracksDrawn({ zoneIndex: wall, exit: { phase: 'ride', time: brace - 1, brace } }, wall),
    ).toBeGreaterThan(0);
  });

  it('shows none once it has given way', () => {
    const brace = mission.zones[wall].exit.brace;
    const broken = { zoneIndex: wall, exit: { phase: 'ride', time: brace, brace } };

    expect(cracksDrawn(broken, wall)).toBe(0);
  });

  it('shows none on a lift that has set its heroes down', () => {
    expect(cracksDrawn({ zoneIndex: hoist + 1, exit: null }, hoist)).toBe(0);
  });
});
