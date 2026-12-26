import { VIEW_WIDTH } from '../../../config.js';
import { EGRETS, SANDBAR } from '../../../data/gallop-passers.js';
import { drawLakeFrame } from '../lake-sprites.js';
import { drawFrameInTheLake } from './in-the-lake.js';
import { spotOf, wayStart } from './passers.js';

const FLAP = [2, 3, 4, 3, 2, 3, 4, 5];
// a bird that has gone up this long is out of sight
const GONE = 260;

const still = (frame, x, y) => ({ frame, x, y, facing: 1 });

export function egretAt([along, up, pace], { gap, x, i }) {
  const due = EGRETS.bolts + along - i * 7;
  const y = SANDBAR.y - 14 - up;
  if (gap > due) {
    return still(gap > due + EGRETS.crouches ? 0 : 1, x + along, y);
  }

  const flown = (due - gap) / 2;
  if (flown > GONE) {
    return null;
  }

  const rise = EGRETS.climbs * (0.7 + pace / 6) * flown * Math.min(1, 0.3 + flown / 40);

  return {
    frame: FLAP[Math.floor(flown / EGRETS.flaps + i) % FLAP.length],
    x: x + along + pace * flown,
    y: y - rise,
    facing: 1,
  };
}

export function drawSandbar(painter, { gallop, raft, sheets, cameraX, tick }) {
  const spot = spotOf(gallop, SANDBAR);
  const x = spot === null ? Infinity : wayStart(gallop, raft) + spot;
  if (x > cameraX + VIEW_WIDTH || x < cameraX - VIEW_WIDTH * 2) {
    return;
  }

  const { context } = painter;
  drawFrameInTheLake(context, sheets, { name: 'npSandbar', x, water: SANDBAR.y, sunk: 10, tick });
  drawLakeFrame(context, sheets, { name: 'npSandbar', x, y: SANDBAR.y });
  EGRETS.birds.forEach((bird, i) => {
    const at = egretAt(bird, { gap: x - raft.x + bird[0], x, i });
    if (at) {
      drawLakeFrame(context, sheets, { name: i % 3 ? 'npEgretsFar' : 'npEgrets', ...at });
    }
  });
}
