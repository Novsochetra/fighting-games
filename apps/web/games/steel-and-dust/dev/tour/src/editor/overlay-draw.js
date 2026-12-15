import { inView, toOverlay } from './screen-map.js';

// what the editor draws over the game: the zones' walls, a faint box round each thing it can pick,
// a box round the one under the pointer and a bold one with a tag round the one picked. Its
// colours are the tour's own tokens, read as plain colours (a canvas cannot read a colour-mix),
// the faint ones drawn see-through
const TAG_SIZE = 11;
const FAINT = 0.35;
const TAG_SHADE = 0.85;
const TAG_PAD = 4;
const DASH = [4, 4];

export function readColors(doc) {
  const style = doc.defaultView.getComputedStyle(doc.documentElement);
  const token = (name) => style.getPropertyValue(`--color-${name}`).trim();

  return {
    picked: token('amber'),
    hover: token('cream'),
    faint: token('sand'),
    edited: token('teal'),
    zone: token('sand'),
    tag: token('night-deep'),
    font: doc.defaultView.getComputedStyle(doc.body).fontFamily,
  };
}

function frame(context, box, { color, width, dash = [], alpha = 1 }) {
  context.globalAlpha = alpha;
  context.setLineDash(dash);
  context.lineWidth = width;
  context.strokeStyle = color;
  context.strokeRect(
    Math.round(box.left) + width / 2,
    Math.round(box.top) + width / 2,
    Math.max(1, Math.round(box.width) - width),
    Math.max(1, Math.round(box.height) - width),
  );
  context.globalAlpha = 1;
}

function tag(context, { text, left, top, colors }) {
  context.font = `${TAG_SIZE}px ${colors.font}`;
  const width = context.measureText(text).width + TAG_PAD * 2;
  const height = TAG_SIZE + TAG_PAD * 2;
  const y = Math.max(0, top - height - 2);

  context.fillStyle = colors.tag;
  context.globalAlpha = TAG_SHADE;
  context.fillRect(Math.round(left), Math.round(y), Math.ceil(width), height);
  context.globalAlpha = 1;

  context.fillStyle = colors.picked;
  context.textBaseline = 'top';
  context.fillText(text, Math.round(left) + TAG_PAD, Math.round(y) + TAG_PAD);
}

function drawZoneWalls(context, { box, cameraX, zones, colors }) {
  context.font = `${TAG_SIZE}px ${colors.font}`;
  zones.forEach((zone, i) => {
    if (zone.left >= cameraX && zone.left <= cameraX + box.width / box.scale) {
      const wall = toOverlay(box, cameraX, { left: zone.left, top: 0 });
      context.setLineDash(DASH);
      context.lineWidth = 1;
      context.strokeStyle = colors.zone;
      context.beginPath();
      context.moveTo(Math.round(wall.left) + 0.5, box.top);
      context.lineTo(Math.round(wall.left) + 0.5, box.top + box.height);
      context.stroke();

      context.fillStyle = colors.zone;
      context.fillText(
        `${i + 1} ${zone.label} →`,
        wall.left + TAG_PAD,
        box.top + box.height - TAG_SIZE * 2,
      );
    }
  });
}

function drawOutlines(context, { box, cameraX, things, colors, edited, outlines }) {
  for (const found of things.filter((thing) => inView(cameraX, thing.box))) {
    const isEdited = edited.has(found.key);
    if (outlines || isEdited) {
      frame(context, toOverlay(box, cameraX, found.box), {
        color: isEdited ? colors.edited : colors.faint,
        width: 1,
        dash: isEdited ? DASH : [],
        alpha: isEdited ? 1 : FAINT,
      });
    }
  }
}

export function drawOverlay(context, scene) {
  const { box, cameraX, colors, hover, picked } = scene;
  context.save();
  context.beginPath();
  context.rect(box.left, box.top, box.width, box.height);
  context.clip();

  drawZoneWalls(context, scene);
  drawOutlines(context, scene);

  if (hover && hover.key !== picked?.thing.key) {
    frame(context, toOverlay(box, cameraX, hover.box), { color: colors.hover, width: 1 });
  }

  if (picked) {
    const at = toOverlay(box, cameraX, picked.thing.box);
    frame(context, at, { color: colors.picked, width: 2 });
    tag(context, { text: picked.label, left: at.left, top: at.top, colors });
  }

  context.restore();
}
