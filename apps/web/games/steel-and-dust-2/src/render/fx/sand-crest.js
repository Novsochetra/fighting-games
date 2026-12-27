import { drawFxFrame, fxFrameAt } from './fx-sheets.js';

// the strips are drawn at a pixel to a world pixel (data/fx-sprites-krut.js)
const FULL_SIZE = 2;

// a shockwave of one whose blows are sand (`fxStyle: 'sand'`), in the tones of his storm: balls of dust that
// roll over each other, a strip for each way they run, as the sun is on their right whichever it is
export function drawSandCrest(painter, { x, y, direction, time }, sheets) {
  const name = direction > 0 ? 'krutDustCrest' : 'krutDustCrestLeft';
  drawFxFrame(painter, sheets, { name, frame: fxFrameAt(name, time), x, y, scale: FULL_SIZE });
}
