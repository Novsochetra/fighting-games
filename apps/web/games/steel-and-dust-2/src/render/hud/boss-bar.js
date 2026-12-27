import { COLORS } from '../../art/colors.js';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { isUnnamed } from '../../sim/bosses/false-naga-rise.js';
import { hiddenShare } from '../../sim/bosses/false-naga-swim.js';
import { drawText, textWidth } from '../text/draw-text.js';
import { drawBar } from './bar.js';
import { fainter } from './fainter.js';
import { drawPlaque } from './hud-frames.js';
import { loudWords } from './loud-words.js';
import { drawPairHeads } from './pair-heads.js';

// a framed bar is a row of its own, as the partner's is, and ends before a phone's buttons
const FRAMED = { x: 36, y: VIEW_HEIGHT - 18, height: 16, inset: 6 };
const ENDS = { mouse: VIEW_WIDTH - 36, touch: 285 };
const LABEL_GAP = 6;

const gauge = ({ hp, hpLag, maxHp }) => ({
  ...{ fraction: hp / maxHp, lag: hpLag / maxHp },
  color: COLORS.red,
});

function drawPlainBar(painter, boss) {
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
    ...gauge(boss),
  });
  if (boss.twin) {
    drawPairHeads(painter, boss);
  }
}

export function framedBox({ touchUsed, coarsePointer }) {
  const { x, y, height } = FRAMED;
  const end = touchUsed || coarsePointer ? ENDS.touch : ENDS.mouse;

  return { x, y, height, width: end - x };
}

function drawFramedBar(painter, boss, { device, hudFrames }) {
  const box = framedBox(device);
  const { name } = boss.def;
  const label = textWidth(name, 1) + LABEL_GAP;
  const y = box.y + 5;

  drawPlaque(painter, hudFrames, 'panel', box);
  drawText(painter, name, { x: box.x + FRAMED.inset, y, color: COLORS.coral });
  drawBar(painter, {
    ...{ x: box.x + FRAMED.inset + label, y, height: 6 },
    width: box.width - FRAMED.inset * 2 - label,
    ...gauge(boss),
  });
}

// where a mission's words need it (`outlinedWords`) the bar stands in a frame
export const barFrame = (game, { hudFrames }) =>
  loudWords(game).outlined ? { device: game.device, hudFrames } : null;

// what swims in the deep is seen through its plate
const HIDES = 0.66;

const isUnseen = (boss) =>
  boss.entering || Boolean(boss.def.comesLate && !boss.shown) || isUnnamed(boss);

function drawPlate(painter, boss, frame) {
  if (frame) {
    drawFramedBar(painter, boss, frame);
  } else {
    drawPlainBar(painter, boss);
  }
}

export function drawBossBar(painter, boss, frame = null) {
  if (!boss || boss.state === 'ko' || isUnseen(boss)) {
    return;
  }

  const share = hiddenShare(boss);
  if (share > 0) {
    drawPlate(fainter(painter, 1 - HIDES * share), boss, frame);
    painter.alpha(1);

    return;
  }

  drawPlate(painter, boss, frame);
}
