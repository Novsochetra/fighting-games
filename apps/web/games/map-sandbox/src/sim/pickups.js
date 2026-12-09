import { heroBox } from './hero.js';

const COIN_REACH = 8;

export function takeCoins(world) {
  const box = heroBox(world.hero);
  for (const coin of world.coins.filter((found) => !found.taken)) {
    const nearX = coin.x >= box.left - COIN_REACH && coin.x <= box.right + COIN_REACH;
    const nearY = coin.y >= box.top - COIN_REACH && coin.y <= box.bottom + COIN_REACH;
    coin.taken = nearX && nearY;
  }
}

export const reachesFlag = (world) => world.flag !== null && world.hero.x >= world.flag.x;
