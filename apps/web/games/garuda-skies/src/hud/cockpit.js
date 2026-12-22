import { smooth } from '../lib/scalar.js';
import { createPixels } from '../ui/pixels.js';
import { colorsOf, drawPanel, drawSill } from './cockpit-panel.js';
import { drawDials } from './cockpit-dials.js';
import { layoutFor } from './cockpit-layout.js';
import { slidLayout, slideOf } from './cockpit-turn.js';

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

  const { aircraft } = flight.you;
  const slide = slideOf(flight.cameras.look(), scene);
  const isTurned = slide.x !== 0 || slide.y !== 0;
  const slid = isTurned ? slidLayout(layout, { x: slide.x, y: slide.y + drop }) : layout;
  if (isTurned) {
    drawSill(pixels, slid, { colors: colorsOf(aircraft), wide: layout.middle });
  }

  pixels.lay(sheetFor(pixels, aircraft, layout), { across: slide.x, down: slide.y + drop });
  if (drop < 4) {
    drawDials(scene, slid, flight);
  }
}
