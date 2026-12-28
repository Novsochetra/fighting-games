import { inView, toOverlay } from '../editor/screen-map.js';

const TAG_SIZE = 12;
const TAG_PAD = 4;
const ROOM = 3;
const HALO = 2;
// beside a picked mark the others stay in sight, but out of its way
const BESIDE = 0.3;

export function readMarkColors(doc) {
  const { defaultView } = doc;
  const style = defaultView.getComputedStyle(doc.documentElement);
  const token = (name) => style.getPropertyValue(`--color-${name}`).trim();

  return {
    open: token('red'),
    picked: token('amber'),
    dark: token('night-deep'),
    font: defaultView.getComputedStyle(doc.body).fontFamily,
  };
}

// drawn a little outside the spot, so its line hides nothing of it
function drawBox(paint, { left, top, width, height }, { color, dark, line }) {
  const sides = [left - ROOM, top - ROOM, width + ROOM * 2, height + ROOM * 2].map(Math.round);
  for (const [style, thick] of [
    [dark, line + HALO],
    [color, line],
  ]) {
    Object.assign(paint, { strokeStyle: style, lineWidth: thick });
    paint.strokeRect(...sides);
  }
}

function drawNumber(paint, text, { box, at, color, dark }) {
  const width = paint.measureText(text).width + TAG_PAD * 2;
  const height = TAG_SIZE + TAG_PAD;
  const left = Math.max(box.left, at.left - ROOM);
  const above = at.top - ROOM - height;
  const top = above < box.top ? at.top + ROOM : above;

  paint.fillStyle = color;
  paint.fillRect(Math.round(left), Math.round(top), Math.ceil(width), height);
  paint.fillStyle = dark;
  paint.fillText(text, Math.round(left) + TAG_PAD, Math.round(top) + TAG_PAD / 2);
}

function drawMark(paint, { mark, number }, { box, camera, colors, picked, hasPicked }) {
  const isPicked = mark.id === picked;
  const color = isPicked ? colors.picked : colors.open;
  const at = toOverlay(box, camera.x, {
    left: mark.x,
    top: mark.y - camera.y,
    width: mark.width,
    height: mark.height,
  });

  paint.globalAlpha = isPicked || !hasPicked ? 1 : BESIDE;
  drawBox(paint, at, { color, dark: colors.dark, line: isPicked ? 3 : 2 });
  drawNumber(paint, String(number), { box, at, color, dark: colors.dark });
}

export function drawMarks(paint, scene) {
  const { box, camera, numbered, picked, colors } = scene;
  paint.save();
  paint.beginPath();
  paint.rect(box.left, box.top, box.width, box.height);
  paint.clip();
  Object.assign(paint, { font: `bold ${TAG_SIZE}px ${colors.font}`, textBaseline: 'top' });

  const seen = numbered.filter(({ mark }) => inView(camera.x, { left: mark.x, width: mark.width }));
  const last = seen.filter(({ mark }) => mark.id === picked);
  [...seen.filter(({ mark }) => mark.id !== picked), ...last].forEach((one) =>
    drawMark(paint, one, { ...scene, hasPicked: last.length > 0 }),
  );

  paint.restore();
}
