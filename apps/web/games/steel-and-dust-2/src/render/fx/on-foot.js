import { FX_SPRITES } from '../../data/fx-sprites.js';
import { dustRuns } from '../../sim/fx/dust-runs.js';

const LEVEL = [{ from: -Infinity, to: Infinity, shift: 0, floor: 1 }];

function skirtRows({ frameHeight, anchorY }, foot, { shift, floor, tall = foot }) {
  const to = Math.min(frameHeight, anchorY + 1 + floor - shift);

  return { from: Math.max(frameHeight - foot, to - tall), to };
}

// its body in as many bands as it leans px at its head, each a px further over
function bodyBands(rows, lean) {
  const bands = Math.abs(lean) + 1;

  return Array.from({ length: bands }, (_, i) => {
    const [from, to] = [i, i + 1].map((at) => Math.round((rows * at) / bands));

    return { from, rows: to - from, over: Math.sign(lean) * (bands - 1 - i) };
  });
}

// a standing thing of dust at a pixel to a world pixel: its body stands straight, and the lowest rows of its picture
// (`foot`) lie on the floor under them, up a low step, round at an edge and on again under it. `lean`: how far its head is
// over to one side
export function drawOnFoot(painter, sheets, { name, frame, x, y, foot, floorAt, lean = 0 }) {
  if (!sheets.ready[name]) {
    return;
  }

  const strip = FX_SPRITES[name];
  const { frameWidth, frameHeight, anchorX, anchorY } = strip;
  const [left, top] = [Math.round(x) - anchorX, Math.round(y) - anchorY];
  const draw = ([column, row], [width, height], { over = 0, down = 0 }) => {
    const source = [frame * frameWidth + column, row, width, height];
    const place = [left + column + over, top + row + down, width, height];
    painter.context.drawImage(sheets.images[name], ...source, ...place);
  };

  if (foot < frameHeight) {
    for (const { from, rows, over } of bodyBands(frameHeight - foot, lean)) {
      draw([0, from], [frameWidth, rows], { over });
    }
  }

  const runs = floorAt ? dustRuns(floorAt, { x, y: Math.round(y), reach: anchorX }) : LEVEL;
  for (const run of runs) {
    const first = Math.max(0, run.from + anchorX);
    const width = Math.min(frameWidth, run.to + anchorX) - first;
    const rows = skirtRows(strip, foot, run);
    if (width > 0 && rows.to > rows.from) {
      draw([first, rows.from], [width, rows.to - rows.from], { down: run.shift });
    }
  }
}
