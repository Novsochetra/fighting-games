import { FX_COLORS } from '../../art/fx-colors.js';
import { FX_SPRITES } from '../../data/fx-sprites.js';
import { hashInt } from '../../lib/math.js';
import { COMES_ABOUT } from '../../sim/bosses/false-naga-swim.js';
import { drawFxFrame } from '../fx/fx-sheets.js';
import { drawInLake, stonesOf } from './false-naga-lake.js';
import { clipped, lineOfTheDeep, underTheLine } from './false-naga-waters.js';

// its middle, under the lake's line: its back breaks it, and its eye is over the name plate all the way
const DEEP = 7;
// it comes up from under the plate, out of the depth it dived to
const DIVED = { deeper: 26, ticks: 12 };
// the bend it comes about in is taller than it is long: so much deeper its back stays under the line
const BENDS_DEEPER = 9;
// the depth takes it back as it turns up out of the lake
const GOES = { deeper: 12, ticks: 10 };
const BUBBLES = { count: 6, lasts: 34, astern: 30 };

function drawBubbles(painter, { x, y, facing, tick, line }) {
  for (let i = 0; i < BUBBLES.count; i++) {
    const beat = tick + i * 7;
    const age = beat % BUBBLES.lasts;
    const seed = hashInt(i * 17 + Math.floor(beat / BUBBLES.lasts) * 41) % 1000;
    const row = Math.round(y + 4 - age * 0.55 - (seed % 5));
    if (row > line) {
      const astern = BUBBLES.astern + age * 0.9 + (seed % 17);
      painter.use(FX_COLORS.jadeFoam).rect(Math.round(x - facing * astern), row, 1, 1);
    }
  }
}

function pictureAt({ turned, tick, facing }) {
  if (turned < COMES_ABOUT) {
    const { frames } = FX_SPRITES.falseNagaTurn;
    const frame = Math.floor((turned / COMES_ABOUT) * frames);

    // its strip is painted as it turns to the left
    return { name: 'falseNagaTurn', frame, facing: -facing };
  }

  const { frames, ticks } = FX_SPRITES.falseNagaDeep;

  return { name: 'falseNagaDeep', frame: Math.floor(tick / ticks) % frames, facing };
}

export function shapeInTheDeep(game, { x, down, facing, turned, time }) {
  const line = lineOfTheDeep(game);
  const comes = Math.max(0, 1 - time / DIVED.ticks) ** 2;
  const bends = turned < COMES_ABOUT ? BENDS_DEEPER : 0;
  const y = Math.round(line + DEEP + down + bends + DIVED.deeper * comes);
  const at = { x: Math.round(x), y, facing, turned, tick: game.tickCount, line };

  return { ...at, ...pictureAt(at), heading: facing };
}

const goneShare = (game, { swim, swam }) =>
  swim ? 0 : Math.min(1, (game.tickCount - (swam?.at ?? -Infinity)) / GOES.ticks);

// it swims through the lake, seen in the open pool and through the arches: their stones hide it
export function drawDeepShape(painter, { game, view, fighter }) {
  const { pool } = fighter;
  const gone = goneShare(game, pool);
  if (gone === 1) {
    return;
  }

  const shape = shapeInTheDeep(game, pool.swim ?? pool.swam);
  shape.y += Math.round(GOES.deeper * gone);

  painter.alpha(1 - gone);
  drawInLake(painter, { game, stones: stonesOf({ game, view }) }, (sheet) =>
    clipped(sheet, underTheLine(game), () => {
      drawBubbles(sheet, { ...shape, facing: shape.heading });
      drawFxFrame(sheet, view.fxSheets, shape);
    }),
  );
  painter.alpha(1);
}
