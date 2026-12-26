import { BALAHA, GALLOP_STRIDE } from '../../data/gallop-run.js';
import { addPrint } from './prints.js';

export const strideFrame = ({ gait }) => Math.floor(gait) % GALLOP_STRIDE.frames;

export function waterRow({ horse }) {
  if (horse.mode === 'going') {
    return horse.y === BALAHA.leaves && horse.hop === 0 ? horse.y : null;
  }

  return horse.y >= BALAHA.waterY ? BALAHA.waterY : null;
}

function strike(game, gallop, frame) {
  const { horse } = gallop;
  const hits = GALLOP_STRIDE.strikes[frame] ?? [];
  if (hits.length) {
    game.io.sfx('hoof', false, { x: horse.x });
  }

  const y = waterRow(gallop);
  if (hits.length && y !== null) {
    gallop.struck = 0;
    hits.forEach(([ahead, kind]) => {
      const x = horse.x + ahead * horse.facing;
      addPrint(gallop, { kind, x, y, facing: horse.facing });
    });
  }
}

// `rate` holds his stride to so many frames a tick, whatever the pace
export function stride(game, gallop, speed, rate = null) {
  const { horse } = gallop;
  const before = strideFrame(horse);
  horse.pose = null;
  horse.gait += rate ?? BALAHA.gait.least + BALAHA.gait.more * speed;
  const frame = strideFrame(horse);
  if (frame !== before) {
    strike(game, gallop, frame);
  }
}
