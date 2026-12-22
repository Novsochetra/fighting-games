import { LION_HEADS, LION_HEAD_COLORS } from '../../art/lion-heads.js';
import { VIEW_HEIGHT } from '../../config.js';
import { isTurnedToStone } from '../../sim/bosses/pair-state.js';
import { PIXEL } from '../fx/fine-pixels.js';
import { textWidth } from '../text/draw-text.js';

const COLUMNS = 20;
const WIDTH = COLUMNS * PIXEL;
const GAP = 3;
const TOP = VIEW_HEIGHT - 21;
const NAME_LEFT = 40;
const AFTER_NAME = 6;
const RUNS = /([a-zA-Z])\1*/g;

function drawHead({ context }, lion, { x, facing }) {
  const colors = LION_HEAD_COLORS[isTurnedToStone(lion) ? 'stone' : lion.kind];

  LION_HEADS[lion.kind].forEach((row, down) => {
    for (const { 0: run, index } of row.matchAll(RUNS)) {
      const column = facing > 0 ? index : COLUMNS - index - run.length;
      context.fillStyle = colors[run[0]];
      context.fillRect(x + column * PIXEL, TOP + down * PIXEL, run.length * PIXEL, PIXEL);
    }
  });
}

// the pair's two heads after the name on their one bar, clear of a phone's buttons over its far end;
// the one that is stone now is grey: no blow reaches it
export function drawPairHeads(painter, lead) {
  const left = NAME_LEFT + textWidth(lead.def.name, 1) + AFTER_NAME;
  drawHead(painter, lead, { x: left, facing: 1 });
  drawHead(painter, lead.twin, { x: left + WIDTH + GAP, facing: -1 });
}
