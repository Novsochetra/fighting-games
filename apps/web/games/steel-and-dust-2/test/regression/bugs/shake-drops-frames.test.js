import { describe, expect, it, vi } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { createPainter } from '../../../src/render/painter.js';
import { drawZoneGrade } from '../../../src/render/scene/zone-grade.js';
import { coverShakenEdges } from '../../../src/render/shake-edges.js';
import { createRecordingContext } from '../../support/recording-canvas.js';

const missionIndex = MISSIONS.findIndex(({ theme }) => theme === 'samborPreiKuk');
const mission = MISSIONS[missionIndex];

const callsOf = (log, name) => log.filter((call) => call.startsWith(`${name}(`));

// Safari copies the whole screen each time it is drawn onto itself, and a gradient made and filled
// anew each frame doubled the work of its GPU process: a fight in Sambor Prei Kuk lost up to 77
// frames in 8 seconds
describe('a fight that dropped frames in Sambor Prei Kuk', () => {
  it('never draws the screen onto itself as a hit shakes it', () => {
    const drawImage = vi.fn();
    const still = { save: () => {}, restore: () => {}, setTransform: () => {} };
    const context = { ...still, canvas: { name: 'screen' }, drawImage };

    const spare = { getContext: () => createRecordingContext(null).context };
    const view = { edgeCopy: null, loaders: { createCanvas: () => spare } };
    const game = { mode: 'play', missionIndex };
    coverShakenEdges(context, { game, view, shake: { x: 3, y: 2 } });

    expect(drawImage.mock.calls.map(([picture]) => picture)).toEqual([spare, spare]);
  });

  it("makes the low sun's round light once, and lays that picture every frame", () => {
    const glows = [];
    const createCanvas = (width, height) => {
      const glow = createRecordingContext({ width, height });
      glows.push(glow);

      return { width, height, getContext: () => glow.context };
    };
    const { context, log } = createRecordingContext({ width: 384, height: 216 });
    const painter = createPainter(context, createCanvas);

    const grade = { sun: ['sunGold', 0.1, 'left', 'round'] };
    const backdrop = { zoneScenes: { byName: { [mission.zones[0].scene]: { grade } } } };
    const game = { fighters: [], tickCount: 0, stage: { zoneIndex: 0 } };
    for (let frame = 0; frame < 3; frame++) {
      drawZoneGrade(painter, { game, mission, backdrop, cameraX: 0 });
    }

    expect(glows).toHaveLength(1);
    expect(callsOf(glows[0].log, 'createRadialGradient')).toHaveLength(1);
    expect(callsOf(log, 'createRadialGradient')).toHaveLength(0);
    expect(callsOf(log, 'drawImage')).toHaveLength(3);
  });
});
