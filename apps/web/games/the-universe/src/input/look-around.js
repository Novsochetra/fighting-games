import { createKeyLook } from '../motion/look-keys.js';

// A drag on the ground turns the head, and round the ship it turns the camera. From space it turns
// the world, so the camera goes the other way, and a key must push against it to move the view
// where it points.
const DRAG_WAYS = { ground: 1, ship: 1, deep: 1, orbit: -1, cosmic: -1, map: -1 };

export function createLookAround(game) {
  const keyLook = createKeyLook();

  return (dt) => {
    const turned = keyLook(game.keys, dt);
    const way = DRAG_WAYS[game.mode] ?? 0;

    game.look.x += turned.x * way;
    game.look.y += turned.y * way;
  };
}
