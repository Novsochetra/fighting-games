import { FLOOD } from '../../data/flood.js';

export function wavesDone(flood, { zoneIndex, waveIndex, inside, clear }) {
  if (zoneIndex !== flood.zone) {
    return zoneIndex > flood.zone ? flood.floors.length : 0;
  }

  return inside && waveIndex >= 0 ? waveIndex + (clear ? 1 : 0) : 0;
}

// the same by place alone, for a hero set down at `x` with no wave come yet (the tour's seek)
export function wavesBefore(flood, { zoneIndex, x }) {
  if (zoneIndex !== flood.zone) {
    return zoneIndex > flood.zone ? flood.floors.length : 0;
  }

  if (x >= flood.leave) {
    return flood.floors.length;
  }

  return Math.max(0, flood.places.filter((at) => at <= x).length - 1);
}

const levelAfter = (flood, done) => flood.levels[Math.min(done, flood.levels.length - 1)];

// rows go down the screen, so the higher water is the smaller row. While a wave is fought the water
// creeps toward its floor, but never past where it is to stand once the wave is down
function creepOf(flood, { done, fought }) {
  const floor = flood.floors[done];
  const [from, next] = [levelAfter(flood, done), levelAfter(flood, done + 1)];
  if (fought >= FLOOD.patience) {
    return Math.max(next, floor - FLOOD.ankle);
  }

  const lip = Math.max(next, floor + FLOOD.lip);

  return from + (lip - from) * (fought / FLOOD.patience);
}

// where the water is going: the level the waves behind have earned, crept up toward the floor of
// the wave being fought, or as high as a place on the way asks (`past`)
export function floodTarget(flood, { done, fighting, fought, turned, x }) {
  if (turned && flood.turned !== null) {
    return flood.turned;
  }

  const called = flood.past.filter(({ at }) => x >= at).map(({ row }) => row);
  const creep = fighting && !flood.boss ? [creepOf(flood, { done, fought })] : [];
  const row = Math.min(levelAfter(flood, done), ...called, ...creep);

  return Math.max(row, flood.limits[done]);
}

export function easeLevel(level, target, { ease, fastest, slowest } = FLOOD) {
  const gap = target - level;
  const pace = Math.max(slowest, Math.min(fastest, Math.abs(gap) * ease));

  return Math.abs(gap) <= pace ? target : level + Math.sign(gap) * pace;
}
