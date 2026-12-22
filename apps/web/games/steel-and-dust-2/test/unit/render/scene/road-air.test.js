import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawRoadAir } from '../../../../src/render/scene/road-air.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const [mission] = MISSIONS;
const [zone] = mission.zones;
const sprites = {
  spout: { ready: true, image: { width: 10, height: 20, recordingId: () => 'spout' } },
};
const spout = { frames: ['spout'], x: 100, foot: 180 };

function logOf(plane) {
  const { context, log } = createRecordingContext(null);
  const ambient = [{ kind: 'loops', plane, loops: [spout] }];
  const byName = { [zone.scene]: { ambient } };
  const backdrop = { zoneScenes: { byName, fx: sprites } };
  const game = { tickCount: 0, stage: {}, terrain: mission.terrain, camera: { x: zone.left } };
  drawRoadAir(createPainter(context), { game, backdrop, mission, cameraX: zone.left });

  return log;
}

describe("the air on a road's own walls", () => {
  it('is drawn on the world, where the ground lies', () => {
    const log = logOf('road');

    expect(log).toContain(`translate(${zone.left},0)`);
    expect(log.find((call) => call.startsWith('drawImage(spout'))).toContain(',95,160,10,20)');
  });

  it('draws nothing at all on a road without any', () => {
    expect(logOf('front')).toEqual([]);
  });
});
