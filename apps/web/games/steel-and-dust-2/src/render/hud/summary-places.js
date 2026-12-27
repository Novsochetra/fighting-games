import { textWidth } from '../text/draw-text.js';

export const ICON = { size: 16, gap: 3, textScale: 2 };

const KINDS = 3;
const [KIND_ROW_Y, TAKE_ROW_Y] = [9, 37];
// of the row: from the panel's ends, between its counts, and its name in front of them
const ROW = { padding: 7, gap: 7, top: 1, label: 'LOOT' };

export const countWidth = (text) => ICON.size + ICON.gap + textWidth(text, ICON.textScale);

const finalText = (value, i) => (i < KINDS ? String(value) : `+${value}`);

// the kinds side by side, and the take under them
function stackedPlaces(box) {
  const middle = box.x + box.width / 2;
  const kinds = [-1, 0, 1].map((side) => ({
    x: middle + side * box.cell,
    y: box.y + KIND_ROW_Y,
  }));

  return { box, spots: [...kinds, { x: middle, y: box.y + TAKE_ROW_Y }], sparkles: 38 };
}

// all of it in one row, the panel no longer than what comes to stand in it
function rowPlaces({ right, y, height }, values) {
  const widths = values.map((value, i) => countWidth(finalText(value, i)));
  const label = textWidth(ROW.label, 1) + ROW.gap;
  const width =
    widths.reduce((sum, count) => sum + count + ROW.gap, label + ROW.padding * 2) - ROW.gap;
  const box = { x: right - width, y, width, height };

  let left = box.x + ROW.padding + label;
  const spots = widths.map((count) => {
    const spot = { x: left + count / 2, left, y: y + ROW.top };
    left += count + ROW.gap;

    return spot;
  });

  return {
    box,
    spots,
    sparkles: widths[KINDS] / 2 + 2,
    labelAt: { x: box.x + ROW.padding, y: y + 7 },
  };
}

// where each count of the loot stands, the take last, in a panel laid out as `summary` (clear-layout.js) says
export const summaryPlaces = (summary, values) =>
  summary.inRow ? rowPlaces(summary, values) : stackedPlaces(summary);
