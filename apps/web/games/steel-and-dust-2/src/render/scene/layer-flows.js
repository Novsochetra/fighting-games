import { clamp } from '../../lib/math.js';
import { loadBackdropImage } from './backdrop-image.js';

// water painted into a layer can pour: its frames, side by side in a sheet of their own, are laid
// over the layer's still paint at `x`, `y` and played one after another, `period` ticks each; the
// loaded sheet marks this same object ready, so the flow's own fields go onto it
export function loadFlow(loaders, folder, flow) {
  return Object.assign(loadBackdropImage(loaders, `${folder}/${flow.name}.png`), flow);
}

export function flowFrame(flow, tick) {
  return Math.floor(tick / flow.period) % flow.frames;
}

// what the heroes near grows (`along`, two places of the camera in its zone): its frames are the one
// thing from ever nearer, and the camera leafs through them on its way from the first to the second
export function grownFrame(flow, cameraX) {
  const [from, to] = flow.along;

  return Math.round(clamp((cameraX - from) / (to - from), 0, 1) * (flow.frames - 1));
}

// a sheet too long for one row has `rows` of them
export function drawFlow(context, flow, { x, y, tick, cameraX }) {
  if (!flow?.ready) {
    return;
  }

  const rows = flow.rows ?? 1;
  const perRow = flow.frames / rows;
  const width = flow.image.width / perRow;
  const height = flow.image.height / rows;

  const frame = flow.along ? grownFrame(flow, cameraX) : flowFrame(flow, tick);
  const [sourceX, sourceY] = [(frame % perRow) * width, Math.floor(frame / perRow) * height];
  const [left, top] = [x + flow.x, y + flow.y];
  context.drawImage(flow.image, sourceX, sourceY, width, height, left, top, width, height);
}
