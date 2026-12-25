import { createKeyLook } from '../motion/look-keys.js';

// A drag on the ground turns the head. From space it turns the world, so the camera goes the other
// way, and an arrow must push against it to move the view where it points.
const DRAG_WAYS = { ground: 1, orbit: -1, cosmic: -1, map: -1 };

export function createLookAround(game) {
  const keyLook = createKeyLook();

  return (dt, isPhotoOpen) => {
    const turned = keyLook(game.keys, dt);
    // the arrows steer the ship itself, and only a photo looks round it
    const way = DRAG_WAYS[game.mode] ?? Number(isPhotoOpen);

    game.look.x += turned.x * way;
    game.look.y += turned.y * way;
  };
}
