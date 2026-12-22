import { describe, expect, it } from 'vitest';
import { lampsBehind, lampsOf } from '../../../../src/data/backdrops/sambor-prei-kuk-lamps.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawRoadAir } from '../../../../src/render/scene/road-air.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

// lamplight takes its color from the road's theme
const mission = { ...MISSIONS[0], theme: 'samborPreiKuk' };
const [zone] = mission.zones;
const sprites = {
  spout: { ready: true, image: { width: 10, height: 20, recordingId: () => 'spout' } },
  'halo-lamp': { ready: true, image: { width: 60, height: 60, recordingId: () => 'halo' } },
};
const spout = { frames: ['spout'], x: 100, foot: 180 };
const spoutsOn = (plane) => ({ kind: 'loops', plane, loops: [spout] });
const LAMPS = [{ name: 'halo-lamp', x: 100, y: 90, alpha: 0.5, flicker: 0 }];

function logOf(effect, plane) {
  const { context, log } = createRecordingContext(null);
  const byName = { [zone.scene]: { ambient: [effect] } };
  const backdrop = { zoneScenes: { byName, fx: sprites } };
  const game = { tickCount: 0, stage: {}, terrain: mission.terrain, camera: { x: zone.left } };
  const scene = { game, backdrop, mission, cameraX: zone.left };
  drawRoadAir(createPainter(context), scene, plane);

  return log;
}

describe("the air on a road's own walls", () => {
  it('is drawn on the world, where the ground lies', () => {
    const log = logOf(spoutsOn('road'), 'road');

    expect(log).toContain(`translate(${zone.left},0)`);
    expect(log.find((call) => call.startsWith('drawImage(spout'))).toContain(',95,160,10,20)');
  });

  it('draws nothing at all on a road without any', () => {
    expect(logOf(spoutsOn('front'), 'road')).toEqual([]);
  });
});

describe('lamplight behind whoever stands before the lamp', () => {
  it('is laid on the screen, though it is drawn among the things of the world', () => {
    const log = logOf(lampsBehind(LAMPS), 'behind');

    expect(log).toContain(`translate(${zone.left},0)`);
    expect(log.filter((entry) => entry.startsWith('drawImage(')).length).toBe(1);
  });

  it('leaves a road whose lamps are all in front of the fight untouched', () => {
    expect(logOf(lampsOf(LAMPS), 'behind')).toEqual([]);
  });
});
