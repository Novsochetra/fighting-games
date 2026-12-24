import { lerp } from './core.js';
import { KINDS } from './plan.js';

const ALONE_SHARE = {
  sun: 0.4,
  orange: 0.4,
  dwarf: 0.45,
  giant: 0.4,
  twin: 0.4,
  pulsar: 0.6,
  hole: 0.6,
};
const GROWN = {
  giant: { kind: 'hyper', share: 0.4 },
  sun: { kind: 'red', share: 0.16 },
  orange: { kind: 'red', share: 0.16 },
  twin: { kind: 'red', share: 0.16 },
};

export const isAlone = ({ planets }) => planets === 0;

export function massOf(kind, share) {
  const [least, most] = KINDS[kind].mass;

  return Math.round(lerp(least, most, share) * 100) / 100;
}

export function fateOf(star, rng) {
  const [growing, size] = [rng.next(), rng.next()];
  const grown = GROWN[star.kind];
  if (grown && growing < grown.share) {
    return { ...star, kind: grown.kind, mass: massOf(grown.kind, size), planets: 0 };
  }

  const company = rng.next();

  return company < (ALONE_SHARE[star.kind] ?? 0) ? { ...star, planets: 0 } : star;
}
