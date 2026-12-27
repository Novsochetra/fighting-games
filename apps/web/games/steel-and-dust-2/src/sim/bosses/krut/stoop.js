import { heroNear } from '../../coop/heroes.js';
import { clearOfThumbs } from '../../fighters/arena-bounds.js';
import { takeRow } from '../../fighters/hover.js';
import { shake } from '../../fx/camera-fx.js';
import { addLyingDust } from '../../fx/lying-dust.js';
import { gatherShadow } from '../../hazards/krut-shadow.js';
import { layGouge } from '../../hazards/krut-feathers.js';
import { spawnShockwave } from '../../hazards/shockwaves.js';
import { groundAt } from '../../stage/terrain.js';
import { setDown } from './flight.js';
import { OUT_OF_SIGHT } from './room.js';

const SHORT_WAVE = 11;

export function gatherOverHero(game, boss, { stoop }, time) {
  const x = clearOfThumbs(game, heroNear(game, boss.x).x);
  boss.ai.stoopAt = x;
  gatherShadow(game, boss, { x, ticks: stoop.landsAt - time, still: stoop.still });
}

export const isWaitingAbove = (move, time) => Boolean(move.stoop) && time < move.stoop.dropsAt;

export function waitAbove(_game, boss) {
  boss.x = boss.ai.stoopAt ?? boss.x;
  takeRow(boss, OUT_OF_SIGHT);
}

export const isDropping = (move, time) =>
  Boolean(move.stoop) && time >= move.stoop.dropsAt && time < move.stoop.landsAt;

export function drop(game, boss, { stoop }, time) {
  const share = (time + 1 - stoop.dropsAt) / (stoop.landsAt - stoop.dropsAt);
  const floor = groundAt(game.terrain, boss.x);
  takeRow(boss, OUT_OF_SIGHT + (floor - OUT_OF_SIGHT) * share * share);
  if (time === stoop.dropsAt) {
    game.io.sfx('swingAxeBig', false, { x: boss.x });
  }
}

export function landHard(game, boss) {
  setDown(game, boss);
  const { x, y } = boss;
  spawnShockwave(game, boss, SHORT_WAVE);
  addLyingDust(game, { sprite: 'krutDustRing', x, y, behind: true });
  layGouge(game, boss);
  shake(game, 5, 16);
  game.io.sfx('heavy', false, { x });
}

// at the end of the ultimate he comes down spent, without a blow
export function landSoftly(game, boss) {
  setDown(game, boss);
  addLyingDust(game, { sprite: 'krutDustRing', x: boss.x, y: boss.y, behind: true });
  game.io.sfx('land', false, { x: boss.x });
}
