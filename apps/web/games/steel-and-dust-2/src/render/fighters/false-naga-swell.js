import { FX_SPRITES } from '../../data/fx-sprites.js';
import { waterAtIt } from '../../sim/bosses/false-naga-places.js';
import { swellOf } from '../../sim/bosses/false-naga-swell.js';
import { drawFxFrame } from '../fx/fx-sheets.js';
import { clipped } from './false-naga-waters.js';

// from the saddle on its top to its foot, and as wide as it and its drops
const TALL = 56;
const HALF = 36;
// its crest stands so far over the saddle, and comes up out of the lake with the hill, or it would be
// there whole from one tick to the next
const CREST = { tall: 34, up: 0.1 };

const crestUnder = (high) => CREST.tall * Math.max(0, 1 - Math.sqrt(high / CREST.up));

// a hill of the lake: only what stands over the water's line is seen, and behind the paving what stands
// over the stones
export function drawSwell(painter, { game, view, fighter }) {
  const swell = swellOf(game, fighter);
  if (!swell) {
    return;
  }

  const { frames, ticks } = FX_SPRITES.falseNagaSwell;
  const x = Math.round(swell.x);
  const line = Math.round(waterAtIt(game, x)) + 1;
  const frame = Math.floor((game.tickCount - swell.since) / ticks) % frames;
  const y = Math.round(line - TALL * swell.high + crestUnder(swell.high));
  clipped(
    painter,
    (context) => context.rect(x - HALF, 0, HALF * 2, line),
    () => drawFxFrame(painter, view.fxSheets, { name: 'falseNagaSwell', frame, x, y }),
  );
}
