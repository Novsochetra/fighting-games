import { TILE } from '../config.js';
import { wrap } from '../lib/scalar.js';
import { PROP_MODELS } from '../models/props/index.js';
import { PROP_LIMIT } from './limits.js';

const BUCKETS = 24;
const BUCKET_SIZE = TILE / BUCKETS;

const bucketOf = (place) => Math.floor(wrap(place, TILE) / BUCKET_SIZE) % BUCKETS;

function sortIntoBuckets(props) {
  const buckets = Array.from({ length: BUCKETS * BUCKETS }, () => []);

  for (const prop of props) {
    buckets[bucketOf(prop.z) * BUCKETS + bucketOf(prop.x)].push(prop);
  }

  return buckets;
}

const nearestGap = (gap) => wrap(gap + TILE / 2, TILE) - TILE / 2;

function isSeen({ axes, lens }, offset, radius) {
  const ahead = offset[0] * axes[2][0] + offset[1] * axes[2][1] + offset[2] * axes[2][2];
  const aside = offset[0] * axes[0][0] + offset[1] * axes[0][1] + offset[2] * axes[0][2];

  return ahead > -radius && Math.abs(aside) < (ahead + radius) * lens[0] * 1.1 + radius * 1.5;
}

function gather(buckets, { reach, radius }, view, numbers) {
  const [eyeX, eyeY, eyeZ] = view.eye;
  const around = Math.min(BUCKETS / 2, Math.ceil(reach / BUCKET_SIZE));
  let count = 0;

  const addProp = (prop) => {
    const offset = [nearestGap(prop.x - eyeX), prop.y - eyeY, nearestGap(prop.z - eyeZ)];
    const isNear = Math.hypot(offset[0], offset[2]) < reach + radius;
    if (count < PROP_LIMIT && isNear && isSeen(view, offset, radius * prop.size)) {
      numbers.set([...offset, prop.turn, prop.size], count * 5);
      count += 1;
    }
  };

  const visited = around * 2 >= BUCKETS ? BUCKETS : around * 2 + 1;
  for (let row = 0; row < visited; row++) {
    for (let column = 0; column < visited; column++) {
      const bucketY = (bucketOf(eyeZ) - around + row + BUCKETS) % BUCKETS;
      const bucketX = (bucketOf(eyeX) - around + column + BUCKETS) % BUCKETS;
      buckets[bucketY * BUCKETS + bucketX].forEach(addProp);
    }
  }

  return count;
}

export function groupProps(props) {
  return [...groupByModel(props)].map(([name, copies]) => {
    const model = PROP_MODELS[name];
    if (!model) {
      throw new Error(`No prop is called "${name}"`);
    }

    return { name, model, buckets: sortIntoBuckets(copies) };
  });
}

function groupByModel(props) {
  const groups = new Map();

  for (const prop of props) {
    if (!groups.has(prop.model)) {
      groups.set(prop.model, []);
    }

    groups.get(prop.model).push(prop);
  }

  return groups;
}

export function createGatherer() {
  const numbers = new Float32Array(PROP_LIMIT * 5);

  return ({ buckets, model }, view) => ({ numbers, count: gather(buckets, model, view, numbers) });
}
