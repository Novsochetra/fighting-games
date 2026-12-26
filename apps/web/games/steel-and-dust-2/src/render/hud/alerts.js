import { COLORS } from '../../art/colors.js';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { cardAge } from '../../data/mission-handoff.js';
import { clamp } from '../../lib/math.js';
import { isUnnamed } from '../../sim/bosses/false-naga-rise.js';
import { hiddenShare } from '../../sim/bosses/false-naga-swim.js';
import { currentZone, missionOf } from '../../sim/stage/mission.js';
import { BANNER_FOREVER } from '../../sim/stage/stage-clear.js';
import { drawText } from '../text/draw-text.js';
import { drawBannerPlate } from './banner-plate.js';
import { drawBar } from './bar.js';
import { fainter } from './fainter.js';
import { drawPairHeads } from './pair-heads.js';
import { drawTitleCard } from './title-card.js';

// what swims in the deep is seen through its plate
const HIDES = 0.66;

const isUnseen = (boss) =>
  boss.entering || Boolean(boss.def.comesLate && !boss.shown) || isUnnamed(boss);

function drawPlate(painter, boss) {
  painter
    .alpha(0.55)
    .use(COLORS.night)
    .rect(36, VIEW_HEIGHT - 22, VIEW_WIDTH - 72, 19);
  painter.alpha(1);
  drawText(painter, boss.def.name, { x: 40, y: VIEW_HEIGHT - 19, color: COLORS.coral });
  drawBar(painter, {
    x: 40,
    y: VIEW_HEIGHT - 11,
    width: VIEW_WIDTH - 80,
    height: 5,
    fraction: boss.hp / boss.maxHp,
    lag: boss.hpLag / boss.maxHp,
    color: COLORS.red,
  });
  if (boss.twin) {
    drawPairHeads(painter, boss);
  }
}

export function drawBossBar(painter, boss) {
  if (!boss || boss.state === 'ko' || isUnseen(boss)) {
    return;
  }

  const share = hiddenShare(boss);
  if (share > 0) {
    drawPlate(fainter(painter, 1 - HIDES * share), boss);
    painter.alpha(1);

    return;
  }

  drawPlate(painter, boss);
}

export function drawGoArrow(painter, game) {
  if (game.goArrowTime <= 0 || game.arena || !currentZone(game)) {
    return;
  }

  const step = (game.tickCount >> 2) % 6;
  const color = (game.goArrowTime >> 4) & 1 ? COLORS.amber : COLORS.butter;
  drawText(painter, 'GO', { x: VIEW_WIDTH - 26, y: 92, color, scale: 2, align: 'right' });
  for (let i = 0; i < 3; i++) {
    const arrowColor = i === step % 3 ? COLORS.white : COLORS.amber;
    drawText(painter, '>', {
      x: VIEW_WIDTH - 20 + i * 5 + (step >> 1),
      y: 92,
      color: arrowColor,
      scale: 2,
    });
  }
}

function drawEdgeArrow(painter, game, enemy) {
  const screenX = enemy.x - game.camera.x;
  if (screenX > -2 && screenX < VIEW_WIDTH + 2) {
    return;
  }

  const onLeft = screenX < 0;
  const y = clamp(enemy.y - 18 * enemy.scale, 40, VIEW_HEIGHT - 30);
  const x = onLeft ? 4 : VIEW_WIDTH - 5;
  if (!((game.tickCount >> 3) & 1)) {
    return;
  }

  painter.alpha(0.9);
  for (let i = 0; i < 4; i++) {
    painter
      .use(enemy.def.boss ? COLORS.scarlet : COLORS.red)
      .rect(onLeft ? x + i : x - i, y - i, 1, i * 2 + 1);
  }

  painter.alpha(1);
}

// raiders still off screen get an arrow at the edge
export function drawOffscreenArrows(painter, game) {
  if (game.mode !== 'play') {
    return;
  }

  for (const enemy of game.fighters) {
    if (enemy.side === 'enemy' && enemy.state !== 'ko' && !enemy.posted) {
      drawEdgeArrow(painter, game, enemy);
    }
  }
}

// a road all of a pale colour has an edge round all its words (`edgedWords`), or round its names only
function isEdged(game) {
  const { edgedNames, edgedWords } = missionOf(game);

  return edgedNames ?? edgedWords ?? game.boss?.def.edgedText;
}

const SUB_OVER = 8;

// most names cross the middle of the screen; a banner with a `place` keeps clear of what is there
function drawNames(painter, { banner, slide, edged }) {
  const { text, sub, color, place } = banner;
  const { x, y, scale } = place ?? { x: banner.x ?? VIEW_WIDTH / 2, y: 78, scale: 3 };
  const style = { align: 'center', edged };
  drawText(painter, text, { ...style, x: x + slide, y, color, scale });
  if (sub) {
    drawText(painter, sub, { ...style, x: x - slide, y: y - SUB_OVER, color: COLORS.sand });
  }
}

export function drawBanner(painter, game) {
  const { banner } = game;
  if (!banner) {
    return;
  }

  banner.startTime ||= banner.time;
  const age = banner.startTime - banner.time;
  const blink = banner.time < BANNER_FOREVER && banner.time < 20 && (banner.time >> 1) % 2;
  if (blink) {
    return;
  }

  if (banner.stamp) {
    drawTitleCard(painter, { banner, age: cardAge(banner, game.clearTime > 0) });
    return;
  }

  drawBannerPlate(painter, { banner, age, over: banner.sub ? SUB_OVER : 0 });
  drawNames(painter, {
    banner,
    slide: age < 6 ? (6 - age) * 10 : 0,
    edged: isEdged(game),
  });
}
