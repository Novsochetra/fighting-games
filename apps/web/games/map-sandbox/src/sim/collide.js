import { heroBox } from './hero.js';
import { isSolid } from './solid.js';

// a hair inside the box, so a hero standing flush against a wall is not inside it
const EPSILON = 0.001;

function cellsOf(tiles, box) {
  const size = tiles.tileSize;

  return {
    first: Math.floor(box.left / size),
    last: Math.floor((box.right - EPSILON) / size),
    top: Math.floor(box.top / size),
    bottom: Math.floor((box.bottom - EPSILON) / size),
  };
}

function hitsSolid(tiles, box) {
  const cells = cellsOf(tiles, box);
  for (let row = cells.top; row <= cells.bottom; row++) {
    for (let column = cells.first; column <= cells.last; column++) {
      if (isSolid(tiles, column, row)) {
        return true;
      }
    }
  }

  return false;
}

export function moveAcross(tiles, hero) {
  hero.x += hero.vx;
  if (!hitsSolid(tiles, heroBox(hero))) {
    return;
  }

  const size = tiles.tileSize;
  const box = heroBox(hero);
  hero.x =
    hero.vx > 0
      ? Math.floor((box.right - EPSILON) / size) * size - (box.right - hero.x)
      : (Math.floor(box.left / size) + 1) * size + (hero.x - box.left);
  hero.vx = 0;
}

export function moveDown(tiles, hero) {
  hero.y += hero.vy;
  hero.onGround = false;
  if (!hitsSolid(tiles, heroBox(hero))) {
    return;
  }

  const size = tiles.tileSize;
  const box = heroBox(hero);
  if (hero.vy > 0) {
    hero.y = Math.floor((box.bottom - EPSILON) / size) * size;
    hero.onGround = true;
  } else {
    hero.y = (Math.floor(box.top / size) + 1) * size + (hero.y - box.top);
  }

  hero.vy = 0;
}
