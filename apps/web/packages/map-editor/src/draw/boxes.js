import { heightAt } from './ground.js';

const DEFAULT_SIZE = 16;

function groundLayerOf(map, kit) {
  const id = Object.keys(kit.layers).find((key) => kit.layers[key].type === 'ground');

  return map.layers.find((layer) => layer.id === id) ?? null;
}

// an object's box in world px, y down
export function itemBox(map, kit, item) {
  const ground = groundLayerOf(map, kit);
  const floorAt = (x) => kit.world.baseline - heightAt(ground, x);
  const shape = kit.kinds?.[item.kind]?.box;
  if (shape) {
    return shape(item, floorAt);
  }

  const bottom = item.y ?? floorAt(item.x);

  return {
    x: item.x - DEFAULT_SIZE / 2,
    y: bottom - DEFAULT_SIZE,
    width: DEFAULT_SIZE,
    height: DEFAULT_SIZE,
  };
}

export function regionBox(kit, item) {
  return { x: item.x, y: item.y ?? 0, width: item.width, height: item.height ?? kit.world.height };
}

export const inBox = (box, [x, y]) =>
  x >= box.x && x <= box.x + box.width && y >= box.y && y <= box.y + box.height;
