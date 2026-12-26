import { FX_COLORS } from '../../../art/fx-colors.js';
import { FALSE_NAGA, LEAPS } from '../../../data/gallop-passers.js';
import { leapX } from '../../../sim/gallop/leaps.js';
import { drawLakeFrame } from '../lake-sprites.js';
import { spotOf } from './passers.js';

function drawBrokenWater(context, sheets, { x, since }) {
  const frame = Math.floor((since / LEAPS.breaks) * 4);
  if (frame >= 0 && frame < 4) {
    drawLakeFrame(context, sheets, { name: 'npLeapFish', frame, x, y: LEAPS.y });
  }
}

export function drawLeaps(context, { gallop, raft, sheets }) {
  for (const leap of gallop.leaps) {
    const x = leapX(gallop, raft, leap);
    const share = leap.time / LEAPS.over;
    if (share < 1) {
      drawLakeFrame(context, sheets, {
        name: 'npLeapFish',
        frame: 4 + Math.min(2, Math.floor(share * 3)),
        x: x + share * LEAPS.along,
        y: LEAPS.y - LEAPS.height * 4 * share * (1 - share),
      });
    }

    drawBrokenWater(context, sheets, { x, since: leap.time });
    drawBrokenWater(context, sheets, { x: x + LEAPS.along, since: leap.time - LEAPS.over + 3 });
  }
}

const shareOfPass = ({ run }, spot) => (spot === null ? -1 : (run.way - spot) / FALSE_NAGA.over);

const nagaShare = (gallop) =>
  shareOfPass(gallop, spotOf(gallop, { beat: FALSE_NAGA.beat, ahead: FALSE_NAGA.after }));

// how deep the lake is under the raft: 1 all the while the False Naga is in the picture
export function deepOf(gallop) {
  const share = nagaShare(gallop);
  const { ramp } = FALSE_NAGA.deep;

  return Math.max(0, Math.min(1, share / ramp, (1 - share) / ramp));
}

export const floorShown = ({ gallop }) => (gallop ? 1 - FALSE_NAGA.deep.floor * deepOf(gallop) : 1);

export function falseNagaX(gallop) {
  const share = nagaShare(gallop);
  if (share < 0 || share > 1) {
    return null;
  }

  const next = FALSE_NAGA.way.findIndex(([at]) => at >= share) || 1;
  const [[from, start], [to, end]] = [FALSE_NAGA.way[next - 1], FALSE_NAGA.way[next]];

  return start + ((end - start) * (share - from)) / (to - from);
}

const heaveAt = (tick) =>
  Math.round(FALSE_NAGA.heaves.by * Math.sin(tick / FALSE_NAGA.heaves.ticks));

function drawBreath(painter, { x, y, tick }) {
  const { jaws, count, ticks, rises, falls } = FALSE_NAGA.breath;
  painter.use(FX_COLORS.jadeFoam).alpha(0.9);
  for (let i = 0; i < count; i++) {
    const age = (tick + (i * ticks) / count) % ticks;
    const size = age < ticks / 3 ? 0.5 : 1;
    const aside = Math.round(Math.sin(age / 5 + i));
    painter.rect(x + jaws[0] - age * falls, y + jaws[1] - age * rises + aside, size, size);
  }

  painter.alpha(1);
}

// low over the lake's floor: what stands on that, the tint of the water and the raft are drawn over it
export function drawFalseNaga(painter, { gallop, raft, sheets, tick }) {
  const along = falseNagaX(gallop);
  if (along === null) {
    return;
  }

  const frame = Math.floor(tick / FALSE_NAGA.period) % FALSE_NAGA.strokes;
  const y = FALSE_NAGA.y + heaveAt(tick);
  const x = raft.x + along;
  drawLakeFrame(painter.context, sheets, { name: 'npFalseNaga', frame, x, y });
  drawBreath(painter, { x, y, tick });
}
