import { smooth } from '../lib/scalar.js';
import { createPixels } from '../ui/pixels.js';
import { drawPanel } from './cockpit-panel.js';
import { drawDials } from './cockpit-dials.js';
import { layoutFor } from './cockpit-layout.js';

const sheets = new Map();

// A cockpit plotted dot by dot is too slow for every frame, so its unmoving part is kept.
function sheetFor(pixels, aircraft, layout) {
  const key = `${aircraft.id} ${pixels.width} ${pixels.height}`;
  if (!sheets.has(key)) {
    sheets.clear();
    const sheet = createPixels(pixels.document.createElement('canvas'));
    sheet.resize(pixels.width, pixels.height);
    drawPanel(sheet, layout, aircraft);
    sheets.set(key, sheet);
  }

  return sheets.get(key);
}

export function drawCockpit(scene, flight) {
  const { pixels, inside } = scene;
  const layout = layoutFor(pixels, scene.area);
  const drop = Math.round((1 - smooth(0.35, 1, inside)) * (pixels.height - layout.top + 40));
  if (drop >= pixels.height) {
    return;
  }

  pixels.lay(sheetFor(pixels, flight.you.aircraft, layout), drop);
  if (drop < 4) {
    drawDials(scene, layout, flight);
  }
}
