import { createTintCache } from '../../src/render/fighters/tint.js';
import { RecordingCanvas } from './recording-canvas.js';

const SHEET = { recordingId: () => 'falseNaga' };
const canvasOf = (width, height) => Object.assign(new RecordingCanvas(), { width, height });

// what a view gives those who draw the False Naga: its sheet has come, the effects' have not
export function falseNagaView() {
  return {
    enemySheets: {
      images: { falseNaga: SHEET },
      ready: { falseNaga: true },
      tints: createTintCache(canvasOf),
    },
    fxSheets: { images: {}, ready: {}, tints: createTintCache(canvasOf) },
  };
}
