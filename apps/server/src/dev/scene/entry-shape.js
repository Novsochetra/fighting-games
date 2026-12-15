import { stringsIn } from './source-tree.js';

// how far up the tree from a number the entry's own name is written: a number in `[630, 'egret']`
// is one step from it, one in `piers('buttress', 48, [148, 236])` two; the nearest are tried first
const FAR = 99;
const LOOK_UP = 4;

export function namesOf(entry) {
  if (Array.isArray(entry)) {
    return entry.filter((field) => typeof field === 'string');
  }

  const named = entry && typeof entry === 'object' ? [entry.kind, entry.name] : [];

  return named.filter((name) => typeof name === 'string');
}

const namesAny = (written, wanted) =>
  written.some((name) => wanted.some((want) => want === name || want.startsWith(`${name}-`)));

export function nearness(ts, node, wanted) {
  let at = node;
  for (let step = 0; step < LOOK_UP && at.parent; step++) {
    at = at.parent;
    if (namesAny(stringsIn(ts, at), wanted)) {
      return step;
    }
  }

  return FAR;
}

export function placeOf(entry) {
  if (typeof entry === 'number') {
    return entry;
  }

  if (Array.isArray(entry)) {
    return entry.find((field) => typeof field === 'number') ?? null;
  }

  return typeof entry?.at === 'number' ? entry.at : null;
}
