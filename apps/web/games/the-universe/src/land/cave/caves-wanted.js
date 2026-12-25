import { apart, scale } from '../vectors.js';
import { MOST_CAVES } from './cave-shape.js';

const NEAR = 760;
const FAR = 980;
const HUBS_APART = 500;

export function spreadOut(hubs, radius) {
  const kept = [];
  for (const hub of hubs) {
    if (kept.every(({ at }) => apart(at, hub.at) * radius > HUBS_APART)) {
      kept.push(hub);
    }
  }

  return kept;
}

export function cavesWanted(hubs, at, { radius, made, empty }) {
  const nearest = hubs
    .map((hub) => ({ hub, far: apart(scale(hub.at, radius), at) }))
    .filter(({ far }) => far < FAR)
    .sort((one, other) => one.far - other.far)
    .slice(0, MOST_CAVES);
  const next = nearest.find(
    ({ hub, far }) => far < NEAR && !made.has(hub.id) && !empty.has(hub.id),
  );

  return { kept: new Set(nearest.map(({ hub }) => hub.id)), next: next?.hub ?? null };
}
