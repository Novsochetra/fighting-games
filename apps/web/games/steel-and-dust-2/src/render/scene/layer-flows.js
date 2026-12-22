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

export function drawFlow(context, flow, { x, y, tick }) {
  if (!flow?.ready) {
    return;
  }

  const width = flow.image.width / flow.frames;
  const height = flow.image.height;
  const sourceX = flowFrame(flow, tick) * width;
  context.drawImage(flow.image, sourceX, 0, width, height, x + flow.x, y + flow.y, width, height);
}
