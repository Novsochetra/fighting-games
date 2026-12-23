import { AP_COLORS } from '../../art/ap-colors.js';
import { inLight } from '../fx/fine-pixels.js';
import { drawHalo } from '../fx/ghost-glow.js';
import { stoneOf } from './hair-at-stone.js';

const LASTS = 6;
// from where to where under her face her hair lies along the edge, and how much of the top of a low stone is lit
const HAIR = { from: 8, to: 48 };
const ALONG = 12;
const GLOW = { wide: 14, tall: 26, alpha: 0.6 };

export function struckLight({ move, moveTime }) {
  const since = Math.min(...move.lashes.map((at) => moveTime - at).filter((ticks) => ticks >= 0));

  return since < LASTS ? Math.ceil((LASTS - since) / 2) / (LASTS / 2) : 0;
}

// the middle of it is the brightest, and it runs out both ways
function lightEdge(painter, { x, top, low, left }) {
  const end = Math.round((low - top) / 4);
  painter.alpha(left / 2);
  painter.context.fillRect(x, top, 1, end);
  painter.context.fillRect(x, low - end, 1, end);
  painter.alpha(left);
  painter.context.fillRect(x, top + end, 1, low - top - end * 2);
}

// the edge that stopped her hair is lit as it strikes, so it is seen what did
export function drawStoneStruck(painter, { fighter, turned }) {
  const stone = stoneOf(fighter);
  const left = stone ? struckLight(fighter) : 0;
  if (left === 0) {
    return;
  }

  const y = Math.round(fighter.y);
  const top = Math.max(Math.round(stone.top), y + HAIR.from);
  const low = Math.min(Math.round(stone.foot), y + HAIR.to);
  const x = Math.round(stone.edge);
  const hue = turned ? 'turned' : 'cold';
  drawHalo(painter, { ...GLOW, x, y: (top + low) / 2, alpha: GLOW.alpha * left, hue });

  inLight(painter.context, () => {
    painter.context.fillStyle = turned ? AP_COLORS.turned[2] : AP_COLORS.halo[2];
    lightEdge(painter, { x, top, low, left });
    if (stone.top >= y + HAIR.from) {
      painter.context.fillRect(stone.side > 0 ? x : x - ALONG + 1, top, ALONG, 1);
    }
  });
  painter.alpha(1);
}
