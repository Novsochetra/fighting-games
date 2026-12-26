import { expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { drawZonePlates } from '../../../src/render/scene/zone-plates.js';
import { createRecordingContext } from '../../support/recording-canvas.js';

// Beng Mealea's outer gate stands on the line between the open moat and the jungle, and the jungle's own
// scene ends on a line of its own further on. With the screen's middle just past the gate, the plates either
// side of that far line were drawn, so the jungle's filled the sky over the moat
const plate = (name) => ({
  ready: true,
  parallax: 0,
  image: { width: 800, recordingId: () => `img(${name})` },
});
const mission = {
  length: 4000,
  zones: [
    { left: 0, right: 768, scene: 'moat' },
    { left: 1068, right: 2220, scene: 'jungle' },
    { left: 2520, right: 3672, scene: 'roofs' },
  ],
};
const GATE = 918;
const zoneScenes = {
  byName: {
    moat: { plate: plate('moat'), cutAt: GATE },
    jungle: { plate: plate('jungle'), cutAt: 1200 },
    roofs: { plate: plate('roofs') },
  },
};

function platesAt(cameraX) {
  const { context, log } = createRecordingContext(null);
  drawZonePlates({ context }, () => {}, { mission, zoneScenes, cameraX });

  return log
    .filter((entry) => entry.startsWith('rect(') || entry.startsWith('drawImage('))
    .map((entry) => entry.replace(/^drawImage\(img\((\w+)\).*/, '$1'));
}

it('keeps the sky before a cut while its line is on the screen', () => {
  const justPast = GATE - VIEW_WIDTH / 2 + 20;

  expect(platesAt(justPast)).toEqual([
    'rect(0,0,172,216)',
    'moat',
    'rect(172,0,212,216)',
    'jungle',
  ]);
});

it('takes the cut ahead once that is the nearer one', () => {
  expect(platesAt(2100)).toEqual(['rect(0,0,168,216)', 'jungle', 'rect(168,0,216,216)', 'roofs']);
});
