import { unit } from '../../land/vectors.js';
import { latTemp } from '../../sim/climate.js';
import { smooth } from '../../sim/core.js';
import { PACK } from '../../sim/engine.js';
import { nearest, regions } from '../../sim/grid.js';
import { AG } from '../../sim/life.js';

const GENES = 4;
const ANIMAL = 1;
const HERD = 0.35;
const SHORE = 1.5;
const STEP_ASIDE = 0.006;
const FREEZING = 268;

function animalsByRegion(planet, life) {
  const animals = new Float32Array(regions.n);
  if (life?.planet !== planet.i) {
    return animals;
  }

  const { pack } = life;
  for (let entry = 0; entry < pack.length; entry += PACK) {
    const [region, kind] = [pack[entry + 1], pack[entry + 2]];
    if (kind === ANIMAL && pack[entry + GENES + AG.habitat] > 0.5) {
      animals[region] += HERD;
    }
  }

  return animals;
}

export function siteWorth({ view, planet, life }, { up, sun }) {
  const animals = animalsByRegion(planet, life);

  return (aim) => {
    const height = view.height(aim.x, aim.y, aim.z);
    const beside = view.height(...unit([aim.x + STEP_ASIDE, aim.y, aim.z]));
    const herds = animals[nearest(regions, aim.toArray())];
    const isWet = view.seaR > 0 && height - view.seaR < SHORE;

    return (
      aim.dot(up) * 0.9 +
      smooth(-0.05, 0.45, aim.dot(sun)) * 1.1 +
      Math.min(1.3, herds) * 1.2 -
      Math.min(2.2, Math.abs(height - beside) / 3.5) -
      (isWet ? 3 : 0) -
      (latTemp(planet, aim.y) < FREEZING ? 0.3 : 0)
    );
  };
}
