import { LIMB } from '../../../data/gallop-fight.js';
import { drawLakeFrame } from '../lake-sprites.js';

const { birds, crouches, climbs, flaps } = LIMB.egrets;
const FLAP = [2, 3, 4, 3, 2, 3, 4, 5];

export function limbBirdAt({ along, up, waits, pace }, { x, since }) {
  const flown = since - waits - crouches;
  if (flown < 0) {
    return { frame: since > waits ? 1 : 0, x: x + along, y: LIMB.y - up };
  }

  return {
    frame: FLAP[Math.floor(flown / flaps) % FLAP.length],
    x: x + along - pace * flown,
    y: LIMB.y - up - climbs * flown * Math.min(1, 0.3 + flown / 40),
  };
}

export function drawLimbBirds({ context }, { gallop: { limb }, sheets }) {
  for (const bird of birds) {
    const at = limbBirdAt(bird, { x: limb.x, since: limb.since });
    drawLakeFrame(context, sheets, { name: 'npEgretsFar', facing: -1, ...at });
  }
}
