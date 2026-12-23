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

function drawRows(context, image, { from, to, x, y }) {
  if (to > from) {
    const width = image.width;
    context.drawImage(image, 0, from, width, to - from, x, y + from, width, to - from);
  }
}

// one that comes up from behind a far shore (`sinkY`) shows only down to that shore's water (`until`,
// a row of the screen), or its feet would lie on the water before it
function drawDown(context, { image, until }, { x, y }) {
  drawRows(context, image, { from: 0, to: Math.min(image.height, until - y), x, y });
}

export function drawLayerPicture(context, layer, { x, y, tick, turn = 0 }) {
  const bend = bendOf(layer);
  if (layer.until !== undefined) {
    drawDown(context, layer, { x, y });

    return;
  }

  if (!bend) {
    context.drawImage(layer.image, x, y);

    return;
  }

  const { image } = layer;

  drawRows(context, image, { from: 0, to: bend.from, x, y });
  drawRows(context, image, { from: bend.to, to: image.height, x, y });

  for (let row = bend.from; row < bend.to; row += bend.rows) {
    const shift = bend.shift(bend.by, row, tick, turn);
    drawRows(context, image, {
      from: row,
      to: Math.min(bend.to, row + bend.rows),
      x: x + shift,
      y,
    });
  }
}
