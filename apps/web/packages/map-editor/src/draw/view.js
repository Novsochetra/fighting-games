import { stripHeight } from './depth-strip.js';

const MIN_ZOOM = 0.25;
const MAX_ZOOM = 8;

export function toScreen(view, [x, y]) {
  return [(x - view.x) * view.zoom, (y - view.y) * view.zoom];
}

export function toWorld(view, [x, y]) {
  return [x / view.zoom + view.x, y / view.zoom + view.y];
}

export function panBy(view, [dx, dy]) {
  return { ...view, x: view.x - dx / view.zoom, y: view.y - dy / view.zoom };
}

// the spot under the pointer stays under it as the view zooms
export function zoomAt(view, point, factor) {
  const zoom = Math.min(MAX_ZOOM, Math.max(MIN_ZOOM, view.zoom * factor));
  const [worldX, worldY] = toWorld(view, point);

  return { zoom, x: worldX - point[0] / zoom, y: worldY - point[1] / zoom };
}

const SCREENS_IN_VIEW = 2.5;

export function fitView(kit, size) {
  const height = kit.world.height + stripHeight(kit);
  const zoom = Math.min(size.height / height, size.width / (kit.screen.width * SCREENS_IN_VIEW));

  return { x: 0, y: (height - size.height / zoom) / 2, zoom };
}
