import { standingWaves } from '../../../data/missions/floods.js';
import { layRush } from './water-sheet.js';

// ticks to a frame: the loop carries each wave to where the next one stood, about a pixel and a
// half a tick
const PERIOD = 6;
// where the water runs down from one zone to the next, its waves rise with the fall up to this much
const FULL_FALL = 14;
const LEAST_FALL = 2;
// a torrent's waves come up out of calm water over this far at each of its ends, a step at a time
const EASE = 24;
const STEP = 4;
// `fx/flood-standing`: the water going to the right in its first row and to the left in its second,
// where the crest is in a frame, and ticks to a frame
const STANDING = { width: 44, height: 48, frames: 4, crest: 24, line: 10, period: 7 };

function drawWaves(context, { strength, ...run }, { image, tick }) {
  if (run.to <= run.from) {
    return;
  }

  context.globalAlpha = Math.min(1, strength);
  layRush(context, image, { ...run, time: tick / PERIOD });
  context.globalAlpha = 1;
}

export function drawFall(context, run, at) {
  const steep = Math.abs(run.fall);
  if (steep >= LEAST_FALL && !run.stands) {
    drawWaves(context, { ...run, rightward: run.fall > 0, strength: steep / FULL_FALL }, at);
  }
}

function drawWave(context, image, { x, row, rightward, frame }) {
  const { width, height, crest, line } = STANDING;
  const left = x - (rightward ? crest : width - 1 - crest);
  const from = [frame * width, rightward ? 0 : height, width, height];
  context.drawImage(image, ...from, left, row - line, width, height);
}

export function drawStanding(context, runs, { art, tick, floods }) {
  if (!runs.some((run) => run.stands) || !art.standing.ready) {
    return;
  }

  for (const flood of floods) {
    standingWaves(floods, flood).forEach((wave, i) => {
      // no two waves of a fall break together
      const frame = Math.floor(tick / STANDING.period + i * 1.5) % STANDING.frames;
      drawWave(context, art.standing.image, { ...wave, frame });
    });
  }
}

function torrentSlices({ from, to }) {
  const ease = Math.min(EASE, Math.floor((to - from) / 2 / STEP) * STEP);
  const slices = [{ from: from + ease, to: to - ease, strength: 1 }];
  for (let away = 0; away < ease; away += STEP) {
    const strength = (away + STEP) / (ease + STEP);
    slices.push({ from: from + away, to: from + away + STEP, strength });
    slices.push({ from: to - away - STEP, to: to - away, strength });
  }

  return slices;
}

// where a zone's water races along the level (`rushes`): a gully's torrent, a sluice, the sea round
// a giant's legs
export function drawTorrents(context, run, at) {
  for (const rush of run.flood.rushes) {
    for (const slice of torrentSlices(rush)) {
      const from = Math.max(slice.from, run.from);
      const to = Math.min(slice.to, run.to);
      drawWaves(context, { ...slice, from, to, row: run.row, rightward: rush.rightward }, at);
    }
  }
}
