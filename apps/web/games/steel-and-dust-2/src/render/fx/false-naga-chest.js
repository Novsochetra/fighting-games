import { CHEST_FRAMES } from '../../data/loot-sprites.js';
import { CHEST_TICKS, chestHeight } from '../../sim/bosses/false-naga-chest.js';
import { drawLootFrame } from '../scene/loot-sheets.js';
import { drawFxFrame } from './fx-sheets.js';

// the column stands so far under the chest that its head breaks round the chest's foot
const COLUMN = { under: 38, frames: [2, 4, 5], long: 5, beside: 5 };
// what is left of it falls back once the chest is on the stones
const FALLS = { from: 36, frame: 6, last: 11, long: 3, stands: 14 };

function drawColumn(painter, sheets, { x, y, time, height }) {
  if (height === null) {
    const frame = Math.min(FALLS.frame + Math.floor((time - FALLS.from) / FALLS.long), FALLS.last);
    drawFxFrame(painter, sheets, { name: 'falseNagaColumn', frame, x, y: y + FALLS.stands });

    return;
  }

  const { frames, long, beside, under } = COLUMN;
  for (const side of [-1, 1]) {
    const frame = frames[(Math.floor(time / long) + side + frames.length) % frames.length];
    const at = { x: x + side * beside, y: y - height + under, facing: side };
    drawFxFrame(painter, sheets, { name: 'falseNagaColumn', frame, ...at });
  }
}

// behind the paving, which hides the foot of it: the freed water brings the chest up
export function drawFalseNagaChest(painter, { x, y, time }, { fxSheets, lootSheets }) {
  if (time >= CHEST_TICKS) {
    return;
  }

  const height = chestHeight(time);
  const middle = Math.round(x);
  drawColumn(painter, fxSheets, { x: middle, y, time, height });
  if (height !== null) {
    const chest = { name: 'chest', frame: CHEST_FRAMES.closed, x: middle, y: y - height };
    drawLootFrame(painter, lootSheets, chest);
  }
}
