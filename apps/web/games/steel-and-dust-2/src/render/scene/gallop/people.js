import { VIEW_WIDTH } from '../../../config.js';
import { LAKE } from '../../../data/boats.js';
import { ACT, ACTS, PERCHES } from '../../../data/gallop-people.js';
import { strandedX, tossAt, untilThrow } from '../../../sim/gallop/stranded.js';
import { drawLakeFrame } from '../lake-sprites.js';
import { drawPieceInTheLake } from './dress-pieces.js';
import { drawFeetFoam } from './foot-foam.js';

const REACH = 60;
// friends stand well beyond the raft, so no one takes them for raiders
const FOOT = LAKE.swell - 24;
const TURN = 6;

// two of them who call are so many ticks apart
const APART = 23;

// the frame a row of [frame, ticks] has come to; undefined once it is over
function frameAt(steps, clock) {
  let left = clock;

  return steps.find(([, ticks]) => (left -= ticks) < 0)?.[0];
}

const lasts = (steps) => steps.reduce((sum, [, ticks]) => sum + ticks, 0);

export function actOf({ thrown, clear = null }, { name, left, tick, i = 0 }) {
  const act = ACTS[name];
  const calling = () => frameAt(act.calls, (tick + i * APART) % lasts(act.calls));
  if (thrown === null) {
    return left < ACT.ready ? act.ready : calling();
  }

  if (thrown < ACT.thanks) {
    return act.thrown;
  }

  return clear === null ? act.still : (frameAt(act.thanks, clear) ?? calling());
}

function drawPerch(painter, { person, x, facing }, { gallop, raft, sheets, pieces, tick }) {
  const { under = [], people, over = [], feet } = PERCHES[person.who];
  const drawPieces = (some) =>
    some.forEach(([name, along, sunk, rows]) =>
      drawPieceInTheLake(painter.context, pieces, {
        ...{ name, x: x + along, water: FOOT, sunk, rows, tick },
      }),
    );

  drawPieces(under);
  const left = untilThrow(gallop, raft, person);
  people.forEach(([name, along, up], i) => {
    const frame = actOf(person, { name, left, tick, i });
    drawLakeFrame(painter.context, sheets, { name, frame, x: x + along, y: FOOT + up, facing });
  });
  drawPieces(over);
  drawFeetFoam(painter, { x, feet, y: FOOT, tick });
}

export function drawStranded(painter, look) {
  const { gallop, raft, cameraX } = look;
  for (const person of gallop.stranded) {
    const x = strandedX(gallop, raft, person);
    if (x > cameraX - REACH && x < cameraX + VIEW_WIDTH + REACH) {
      const facing = x > raft.x + raft.width / 2 ? -1 : 1;
      drawPerch(painter, { person, x, facing }, look);
    }
  }
}

export function drawTosses(painter, { gallop, raft, sheets }) {
  for (const basket of gallop.tosses) {
    const { x, rise } = tossAt(basket);
    const frame = Math.floor(basket.time / TURN) % 4;
    drawLakeFrame(painter.context, sheets, {
      name: 'npGift',
      frame,
      x: raft.x + x,
      y: raft.y - 8 - rise,
    });
  }
}
