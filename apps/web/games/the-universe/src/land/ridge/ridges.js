import { makeCells } from './cells.js';
import { settleCrests } from './crest.js';
import { makeNetwork } from './network.js';

const MOLTEN = 0.25;

const amountFor = ({ magma, shape }) =>
  Math.min(1, 0.45 + shape.uplift * 0.6) * Math.max(0, 1 - Math.max(0, magma) / MOLTEN);

export function makeRidges(seed, radius) {
  const network = makeNetwork(seed, radius);

  return { network, cells: makeCells(network), crests: [], relief: 1 };
}

export function settleRidges(ridges, planet, ground) {
  ridges.relief = planet.relief;
  ridges.crests = settleCrests(ridges.network, {
    ground,
    sea: planet.sea,
    relief: planet.relief,
    amount: amountFor(planet),
  });

  return ridges;
}
