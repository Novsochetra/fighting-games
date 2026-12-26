import { VIEW_WIDTH } from '../../config.js';
import { lastOf } from '../../lib/lists.js';
import { drawStir } from './layer-stir.js';

const PLUME_ROWS = 3;
const RIPPLE_ROWS = 2;
const HANG_ROWS = 3;

function plumeShift(plume, row, tick) {
  const height = Math.max(0, (plume.foot - row) / plume.foot);
  const breath = 0.6 + 0.4 * Math.sin((tick / plume.period) * Math.PI * 2);
  const climb = Math.sin((tick / plume.period) * Math.PI * 6 + row / 9);

  return Math.round(-plume.lean * height * height * breath + (plume.sway ?? 0) * height * climb);
}

function rippleShift(ripple, row, tick) {
  return Math.round(ripple.amount * Math.sin((tick / ripple.period) * Math.PI * 2 + row * 0.9));
}

// what hangs from the top of the view (`hang`: roots, boughs, creepers) is held there and swings
// further the lower it hangs, a little late behind what it hangs from. Once its boss has turned (`turn`,
// 0 to 1) a harder wind may shake it on top of that (`turned`, a swing of its own)
function hangShift(hang, row, tick, turn) {
  const { from = 0, to, turned } = hang;
  const share = (row - from) / (to - from);
  const swingOf = ({ amount, period }) =>
    amount * share * share * Math.sin((tick / period) * Math.PI * 2 - share * 1.2);
  const shaken = turned && turn ? turn * swingOf(turned) : 0;

  return Math.round(swingOf(hang) + shaken);
}

function bendOf(layer) {
  if (layer.hang) {
    const { from = 0, to } = layer.hang;

    return { from, to, rows: HANG_ROWS, shift: hangShift, by: layer.hang };
  }

  if (layer.plume) {
    return { from: 0, to: layer.plume.foot, rows: PLUME_ROWS, shift: plumeShift, by: layer.plume };
  }

  if (layer.ripple) {
    const to = layer.image.height;

    return { from: layer.ripple.top, to, rows: RIPPLE_ROWS, shift: rippleShift, by: layer.ripple };
  }

  return null;
}

// most of a layer's picture is clear, and a clear pixel costs a phone as much as a painted one: only
// the part within its painted `box` ([x, y, width, height], data/backdrops/painted-boxes/) is laid, and none of it
// once that is off the screen, however a shake or a ride has moved the world
const OFF_SCREEN = 64;

const paintedBox = ({ box, image }) => box ?? [0, 0, image.width, image.height];

const isSeen = (left, width) => left < VIEW_WIDTH + OFF_SCREEN && left + width > -OFF_SCREEN;

function drawRows(context, layer, { from, to, x, y }) {
  const [left, top, width, height] = paintedBox(layer);
  const first = Math.max(from, top);
  const rows = Math.min(to, top + height) - first;
  if (rows > 0 && width > 0 && isSeen(x + left, width)) {
    context.drawImage(layer.image, left, first, width, rows, x + left, y + first, width, rows);
  }
}

// neighbouring strips that a bend moves alike are laid as one: a sway of a pixel or two is some four
// pictures instead of sixty
function bentRuns(bend, { tick, turn }) {
  const runs = [];
  for (let row = bend.from; row < bend.to; row += bend.rows) {
    const shift = bend.shift(bend.by, row, tick, turn);
    const to = Math.min(bend.to, row + bend.rows);
    const last = lastOf(runs);
    if (last?.shift === shift) {
      last.to = to;
    } else {
      runs.push({ from: row, to, shift });
    }
  }

  return runs;
}

function drawWhole(context, layer, { x, y }) {
  if (layer.box) {
    drawRows(context, layer, { from: 0, to: layer.image.height, x, y });
  } else {
    context.drawImage(layer.image, x, y);
  }
}

// a bank of cloud that goes a little way and comes back (`sway`), so it is never far from where
// the picture was composed, however late the heroes come to it
function swayOf({ sway }, tick) {
  return sway ? Math.round(sway.amount * Math.sin((tick / sway.period) * Math.PI * 2)) : 0;
}

export function drawLayerPicture(context, layer, { x: left, y, tick, turn = 0 }) {
  const x = left + swayOf(layer, tick);
  drawPainted(context, layer, { x, y, tick, turn });
  drawStir(context, layer, { x, y, tick });
}

// one that comes up from behind a far shore (`sinkY`) shows only down to that shore's water (`until`,
// a row of the screen), or its feet would lie on the water before it
function drawPainted(context, layer, { x, y, tick, turn }) {
  const { until, image } = layer;
  if (until !== undefined) {
    drawRows(context, layer, { from: 0, to: Math.min(image.height, until - y), x, y });

    return;
  }

  const bend = bendOf(layer);
  if (!bend) {
    drawWhole(context, layer, { x, y });

    return;
  }

  drawRows(context, layer, { from: 0, to: bend.from, x, y });
  drawRows(context, layer, { from: bend.to, to: image.height, x, y });
  for (const { from, to, shift } of bentRuns(bend, { tick, turn })) {
    drawRows(context, layer, { from, to, x: x + shift, y });
  }
}
