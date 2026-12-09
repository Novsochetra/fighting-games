import { COIN, FLAG, HERO, HERO_FACE, POLE, SKY } from '../art/palette.js';
import { FLAG_HEIGHT, FLOOR_Y, VIEW_HEIGHT, VIEW_WIDTH } from '../config.js';
import { HERO_HEIGHT, HERO_WIDTH } from '../sim/hero.js';
import { drawScenery } from './draw-scenery.js';
import { drawTiles } from './draw-tiles.js';

const COIN_SIZE = 6;

function drawPickups(context, { coins, flag }) {
  context.fillStyle = COIN;
  for (const coin of coins.filter((found) => !found.taken)) {
    context.fillRect(coin.x - COIN_SIZE / 2, coin.y - COIN_SIZE / 2, COIN_SIZE, COIN_SIZE);
  }

  if (flag) {
    context.fillStyle = POLE;
    context.fillRect(flag.x, FLOOR_Y - FLAG_HEIGHT, 2, FLAG_HEIGHT);
    context.fillStyle = FLAG;
    context.fillRect(flag.x + 2, FLOOR_Y - FLAG_HEIGHT, 14, 9);
  }
}

function drawHero(context, hero) {
  context.fillStyle = HERO;
  context.fillRect(hero.x - HERO_WIDTH / 2, hero.y - HERO_HEIGHT, HERO_WIDTH, HERO_HEIGHT);
  context.fillStyle = HERO_FACE;
  context.fillRect(hero.x + hero.facing * 2 - 2, hero.y - HERO_HEIGHT + 3, 4, 4);
}

function drawHud(context, world) {
  const taken = world.coins.filter((coin) => coin.taken).length;
  context.fillStyle = POLE;
  context.font = '8px sans-serif';
  context.fillText(`Coins ${taken}/${world.coins.length}  Falls ${world.deaths}`, 6, 12);
  if (world.cleared) {
    context.fillText('Flag reached. Press R to go again.', 80, VIEW_HEIGHT / 2);
  }
}

export function drawWorld(context, world) {
  context.setTransform(1, 0, 0, 1, 0, 0);
  context.fillStyle = SKY;
  context.fillRect(0, 0, VIEW_WIDTH, VIEW_HEIGHT);

  context.setTransform(1, 0, 0, 1, -Math.round(world.camera), 0);
  drawScenery(context, { scenery: world.scenery, camera: world.camera, lanes: [0, 1] });
  drawTiles(context, { tiles: world.tiles, camera: world.camera });
  drawPickups(context, world);
  drawHero(context, world.hero);
  drawScenery(context, { scenery: world.scenery, camera: world.camera, lanes: [2] });

  context.setTransform(1, 0, 0, 1, 0, 0);
  drawHud(context, world);
}
