import { COLORS } from '../../art/colors.js';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { cardAge } from '../../data/mission-handoff.js';
import { clamp } from '../../lib/math.js';
import { isStone } from '../../sim/bosses/stone.js';
import { currentZone, missionOf } from '../../sim/stage/mission.js';
import { BANNER_FOREVER } from '../../sim/stage/stage-clear.js';
import { GO } from '../../sim/stage/zones.js';
import { drawZoneName } from './banner-place.js';
import { drawBannerPlate } from './banner-plate.js';
import { drawBossWords } from './boss-words.js';
import { clearLayout } from './clear-layout.js';
import { drawLoudText, loudWords } from './loud-words.js';
import { drawTitleCard } from './title-card.js';
import { HUD_BOTTOM } from './top-bar.js';

// the highest row of an arrow at the edge: beside the purse, and under it where words keep clear of the panels
const EDGE_TOP = { plain: 40, clear: HUD_BOTTOM + 6 };
const LOW = { y: 194, short: 12 };
const OVER_PAD = 98;

// the word itself stands over the road for a moment first, and once is enough
const isCalled = (game) => Boolean(loudWords(game).outlined) && game.banner?.text === GO;

const showsGo = (game) =>
  game.goArrowTime > 0 && !game.arena && Boolean(currentZone(game)) && !isCalled(game);

// GO and its arrows: what else is written keeps off them
export const goBox = (game) =>
  showsGo(game) ? { left: VIEW_WIDTH - 41, top: loudWords(game).goY, width: 37, height: 10 } : null;

export function drawGoArrow(painter, game) {
  if (!showsGo(game)) {
    return;
  }

  const step = (game.tickCount >> 2) % 6;
  const color = (game.goArrowTime >> 4) & 1 ? COLORS.amber : COLORS.butter;
  const { draw, goY } = loudWords(game);
  draw(painter, 'GO', { x: VIEW_WIDTH - 26, y: goY, color, scale: 2, align: 'right' });
  for (let i = 0; i < 3; i++) {
    const arrowColor = i === step % 3 ? COLORS.white : COLORS.amber;
    draw(painter, '>', {
      x: VIEW_WIDTH - 20 + i * 5 + (step >> 1),
      y: goY,
      color: arrowColor,
      scale: 2,
    });
  }
}

// a phone's stick and its buttons lie over the lower half of both edges
function lowestArrow(game) {
  const { device } = game;
  const isOverPad = loudWords(game).outlined && (device.touchUsed || device.coarsePointer);

  return isOverPad ? OVER_PAD : VIEW_HEIGHT - 30;
}

function drawEdgeArrow(painter, game, enemy) {
  const screenX = enemy.x - game.camera.x;
  if (screenX > -2 && screenX < VIEW_WIDTH + 2) {
    return;
  }

  const onLeft = screenX < 0;
  const highest = loudWords(game).outlined ? EDGE_TOP.clear : EDGE_TOP.plain;
  const y = clamp(enemy.y - 18 * enemy.scale, highest, lowestArrow(game));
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

// a stone lion keeps his arrow; a boss who flies off where nobody can find him (`roams`) has none
const isGoneOff = (enemy) => isStone(enemy) && Boolean(enemy.move.roams);

// raiders still off screen get an arrow at the edge
export function drawOffscreenArrows(painter, game) {
  if (game.mode !== 'play') {
    return;
  }

  for (const enemy of game.fighters) {
    if (enemy.side === 'enemy' && enemy.state !== 'ko' && !enemy.posted && !isGoneOff(enemy)) {
      drawEdgeArrow(painter, game, enemy);
    }
  }
}

// over the paving at the screen's foot, for an end that is not to be written across
function drawLowBanner(painter, { text, color }, age) {
  const scale = text.length > LOW.short ? 2 : 3;
  drawLoudText(painter, text, {
    x: VIEW_WIDTH / 2,
    y: LOW.y + Math.max(0, 4 - age) * 2,
    color,
    scale,
    align: 'center',
  });
}

// a road all of a pale colour has an edge round all its words (`edgedWords`), or round its names only
function isEdged(game) {
  const { edgedNames, edgedWords } = missionOf(game);

  return edgedNames ?? edgedWords ?? game.boss?.def.edgedText;
}

const SUB_OVER = 8;

// most names cross the middle of the screen; a banner with a `place` keeps clear of what is there
function drawNames(painter, { banner, draw, slide, edged }) {
  const { text, sub, color, place } = banner;
  const { x, y, scale } = place ?? { x: banner.x ?? VIEW_WIDTH / 2, y: 78, scale: 3 };
  const style = { align: 'center', edged };
  draw(painter, text, { ...style, x: x + slide, y, color, scale });
  if (sub) {
    draw(painter, sub, { ...style, x: x - slide, y: y - SUB_OVER, color: COLORS.sand });
  }
}

function drawLoudBanner(painter, game, age) {
  const { banner } = game;
  const { draw, outlined, nameRows } = loudWords(game);
  if (outlined && drawBossWords(painter, game, age)) {
    return;
  }

  const slide = age < 6 ? (6 - age) * 10 : 0;
  if (nameRows && !banner.sub) {
    // the last combo's card may still be leaving on the right
    drawZoneName(painter, game, { rows: nameRows, slide: -slide });
    return;
  }

  drawBannerPlate(painter, { banner, age, over: banner.sub ? SUB_OVER : 0 });
  drawNames(painter, { banner, draw, slide, edged: isEdged(game) });
}

function drawStamped(painter, game) {
  const { banner } = game;
  const age = cardAge(banner, game.clearTime > 0);
  const place = clearLayout(game).card;
  drawTitleCard(painter, { banner, age, place, loud: loudWords(game).outlined });
}

const isBlinkedOut = ({ time }) => time < BANNER_FOREVER && time < 20 && (time >> 1) % 2;

export function drawBanner(painter, game) {
  const { banner } = game;
  if (!banner) {
    return;
  }

  banner.startTime ||= banner.time;
  const age = banner.startTime - banner.time;
  if (isBlinkedOut(banner)) {
    return;
  }

  if (banner.stamp) {
    drawStamped(painter, game);
  } else if (banner.low) {
    drawLowBanner(painter, banner, age);
  } else {
    drawLoudBanner(painter, game, age);
  }
}
