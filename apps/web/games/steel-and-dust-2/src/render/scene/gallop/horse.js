import { GROUND_Y, VIEW_WIDTH } from '../../../config.js';
import { FALSE_NAGA } from '../../../data/gallop-passers.js';
import { BALAHA } from '../../../data/gallop-run.js';
import { strideFrame, waterRow } from '../../../sim/gallop/gait.js';
import { drawLakeFrame } from '../lake-sprites.js';
import { HORSE, drawDrips } from './drips.js';
import { drawGarland, drawGarlandMirror } from './garland.js';
import { HORSE_POSES } from './horse-poses.js';
import { drawBroken, shakeOf } from './reflection.js';
import { deepOf } from './swimmers.js';

const REFLECTED = 0.8;
const TIED = new Set(['waiting', 'pulling']);
// before he has come the rope lies coiled on the deck
const UNTIED = new Set(['away', 'far', 'near', 'coming', 'rearing']);
const UNSEEN = new Set(['away', 'far', 'near', 'farewell', 'gone']);
// how far over the water the rope is tied to his garland in each frame of the gallop, and standing
const TIES = [29, 27, 30, 27, 27, 28, 31, 31];
const TIED_STANDING = 27;
const TIED_LOW = { lower: 25 };
// the raft's own end of it, on the post at its bow
const POST = { x: 184, rise: 11 };
// the rope he has slipped falls to the water over this many ticks
const THROWN = 22;
// how high the rope flies from the post to his neck
const FLOWN = 26;

const pictureOf = (horse) =>
  horse.pose
    ? { name: 'npHorsePoses', frame: HORSE_POSES[horse.pose] }
    : { name: 'npHorse', frame: strideFrame(horse) };

export function drawHorseMirror(painter, { gallop, raft, sheets, tick }) {
  const { horse } = gallop;
  const row = waterRow(gallop);
  if (row === null || UNSEEN.has(horse.mode)) {
    return;
  }

  const { context } = painter;
  const picture = pictureOf(horse);
  // fainter while the False Naga swims under him, so the two are not read as one
  const clear = 1 - FALSE_NAGA.deep.mirror * deepOf(gallop);
  context.globalAlpha = REFLECTED * clear;
  drawBroken(context, sheets, {
    ...{ name: `${picture.name}Mirror`, frame: picture.frame, tick, shake: shakeOf(gallop) },
    ...{ x: horse.x, y: row + 1, facing: horse.facing },
  });
  context.globalAlpha = 1;
  if (TIED.has(horse.mode)) {
    drawGarlandMirror(painter, { ...ropeOf({ horse, raft }), clear, tick, shake: shakeOf(gallop) });
  }
}

// where the end nobody holds any more comes to rest, trailing back along the raft in the water
const TRAILS = { x: 146, y: 200 };

const between = (from, to, share) => ({
  x: from.x + (to.x - from.x) * share,
  y: from.y + (to.y - from.y) * share,
});

const postOf = (raft) => ({ x: raft.x + POST.x, y: raft.y - POST.rise + (raft.bob ?? 0) });

function drawSlipped(painter, { horse, raft, sheets, tick }) {
  const from = postOf(raft);
  const share = horse.mode === 'ashore' ? Math.min(1, horse.clock / THROWN) : 1;
  const held = { x: raft.x + raft.width + BALAHA.lead.taut, y: BALAHA.waterY - TIED_STANDING };
  const to = between(held, { x: raft.x + TRAILS.x, y: TRAILS.y }, share);
  drawGarland(painter, { from, to, sheets, tick });
}

function ropeOf({ horse, raft }) {
  const from = postOf(raft);
  const rise = horse.pose ? (TIED_LOW[horse.pose] ?? TIED_STANDING) : TIES[strideFrame(horse)];
  const share = horse.mode === 'waiting' ? Math.min(1, horse.clock / BALAHA.ties) : 1;
  const end = between(from, { x: horse.x + 2, y: horse.y - rise }, share);
  end.y -= FLOWN * Math.sin(Math.PI * share);

  return { from, to: end };
}

// how many ticks the lake still runs off him once he has landed
const WET = 54;

function drawWet(painter, { mode, clock, x, y }) {
  const left = { ashore: 1, landed: 1 - clock / WET }[mode] ?? 0;
  if (left > 0) {
    const falls = { x: Math.round(x), y: Math.max(Math.round(y), GROUND_Y) };
    drawDrips(painter, { ...falls, time: clock, left, from: HORSE });
  }
}

function drawHorse(painter, { gallop, raft, sheets, tick }) {
  const { horse } = gallop;
  // over the raft's own water it lies on top of the lake's light, so it is drawn after that
  if (horse.mode === 'going') {
    drawHorseMirror(painter, { gallop, raft, sheets, tick });
  }

  const y = horse.y - horse.hop;
  const place = { x: horse.x, y, facing: horse.facing };
  drawLakeFrame(painter.context, sheets, { ...pictureOf(horse), ...place });
  drawWet(painter, horse);
  if (TIED.has(horse.mode)) {
    drawGarland(painter, { ...ropeOf({ horse, raft }), sheets, tick });
  }
}

export function drawBalaha(painter, look) {
  const { horse } = look.gallop;
  if (!TIED.has(horse.mode) && !UNTIED.has(horse.mode)) {
    drawSlipped(painter, { ...look, horse });
  }

  const seen = horse.x > look.cameraX - 90 && horse.x < look.cameraX + VIEW_WIDTH + 90;
  if (seen && !UNSEEN.has(horse.mode)) {
    drawHorse(painter, look);
  }
}
