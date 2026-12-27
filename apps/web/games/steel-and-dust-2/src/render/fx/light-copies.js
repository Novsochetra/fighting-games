import { heroSheetFor } from '../fighters/hero-sheets.js';
import { drawHeroFrame } from '../fighters/hero-sprites.js';
import { statueInks } from '../fighters/statue-inks.js';

const SOLID = 0.92;
const DIMMER = 0.12;
// it burns fresh as it is left and as it swings, and cools between
const FRESH_TICKS = 6;
const [FRESH, COOLED] = [12, 1];

// it holds the follow-through of its cut, and swings the cut once more when the cuts land
export function copyFrame(copy) {
  const [strip, strike] = copy.sprite;

  return [strip, copy.swungAt === null ? strike + 1 : strike];
}

export const isFresh = ({ time, swungAt }) => time <= FRESH_TICKS || swungAt !== null;

function drawCopy(painter, sheet, copy) {
  const breath = (copy.time >> 2) % 2;
  painter.alpha(isFresh(copy) ? SOLID : SOLID - breath * DIMMER);
  drawHeroFrame(painter, sheet, {
    frame: copyFrame(copy),
    x: copy.x,
    y: copy.y,
    facing: copy.direction,
    recolour: statueInks(sheet.heroId, { life: isFresh(copy) ? FRESH : COOLED }),
    row: 0,
  });
  painter.alpha(1);
}

export function drawLightCopies(painter, { summons, view }) {
  for (const copy of summons) {
    if (copy.kind === 'lightCopy') {
      drawCopy(painter, heroSheetFor(view, copy.hero), copy);
    }
  }
}
