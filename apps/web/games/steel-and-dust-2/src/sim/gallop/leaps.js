import { LEAPS } from '../../data/gallop-passers.js';
import { hashInt } from '../../lib/math.js';

const SALT = 9100;
const shareOf = (i, slot) => hashInt(hashInt(SALT + i) + slot) / 4294967296;

export const leapX = ({ run }, raft, { spot }) => raft.x + spot - run.way;

// the fish that leaps as the raft comes by it: where along the way, and how far ahead of the stern
function fishAt(i) {
  const [least, most] = LEAPS.ahead;

  return {
    spot: i * LEAPS.every + shareOf(i, 0) * LEAPS.loose,
    ahead: least + shareOf(i, 1) * (most - least),
  };
}

// none begins a leap that would end on a bank, or on a raft that comes up astern
function startNext(gallop, [raft, ...others]) {
  const { spot, ahead } = fishAt(gallop.leapt);
  if (gallop.run.way + ahead < spot) {
    return;
  }

  gallop.leapt += 1;
  const x = leapX(gallop, raft, { spot });
  if (!others.length && x > gallop.lake.from && x + LEAPS.along + LEAPS.clear < gallop.lake.to) {
    gallop.leaps.push({ spot, time: 0 });
  }
}

// once off the water a fish goes over and in at its own pace, whatever the raft does
export function updateLeaps(gallop, boats) {
  gallop.leaps.forEach((leap) => {
    leap.time += 1;
  });
  gallop.leaps = gallop.leaps.filter(({ time }) => time < LEAPS.over + LEAPS.breaks);
  startNext(gallop, boats);
}
