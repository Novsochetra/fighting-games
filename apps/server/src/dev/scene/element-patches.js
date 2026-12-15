import { endWithComma, numbersIn, pastSpaces, sourceOf } from './source-tree.js';
import { namesOf, nearness, placeOf } from './entry-shape.js';

function leaves(value, path = []) {
  if (value && typeof value === 'object') {
    return Object.entries(value).flatMap(([key, inner]) =>
      leaves(inner, [...path, Array.isArray(value) ? Number(key) : key]),
    );
  }

  return [[path.join('/'), value]];
}

// a copy is its entry as it is, or with one number changed (its place); which number, and to what
export function changedNumber(entry, copy) {
  const before = new Map(leaves(entry));
  const after = leaves(copy);
  const changed = after.filter(([path, value]) => before.get(path) !== value);
  if (before.size !== after.length || changed.length > 1) {
    return null;
  }

  if (changed.length === 0) {
    return { was: null, now: null };
  }

  const [[path, now]] = changed;
  const was = before.get(path);

  return typeof was === 'number' && typeof now === 'number' ? { was, now } : null;
}

// the elements of lists written in the files that hold the entry's place: the entry itself
// (`[630, 'egret']`, `{ at: 488, … }`) or the number it was made from (`148` in a list of piers).
// Each list the place's number sits in, however deep, may be the one, and trying each says which
const DEEPEST = 4;

function listElementsAround(ts, number) {
  const found = [];
  let element = number;
  for (let depth = 0; depth < DEEPEST && element.parent; depth++) {
    if (ts.isArrayLiteralExpression(element.parent) && !ts.isSpreadElement(element)) {
      found.push({ element, depth });
    }

    element = element.parent;
  }

  return found;
}

export function elementsAt(ts, { sources, entry }) {
  const wanted = namesOf(entry);
  const found = [];
  for (const [file, { tree, text }] of sources) {
    for (const number of numbersIn(ts, tree, placeOf(entry))) {
      const near = nearness(ts, number, wanted);
      for (const { element, depth } of listElementsAround(ts, number)) {
        const named = namesOf(entry).length === 0 || element !== number ? 0 : 1;
        found.push({ file, tree, text, element, rank: near + depth + named });
      }
    }
  }

  return found;
}

function removal({ file, tree, text, element, rank }) {
  return {
    file,
    start: element.getStart(tree),
    end: pastSpaces(text, endWithComma(text, element.end)),
    text: '',
    rank,
  };
}

function copying({ file, tree, text, element, rank }, { was, now }, ts) {
  const start = element.getStart(tree);
  const written = text.slice(start, element.end);
  const at = was === null ? null : numbersIn(ts, element, was)[0];
  if (was !== null && !at) {
    return null;
  }

  const copy = at
    ? written.slice(0, at.getStart(tree) - start) + sourceOf(now) + written.slice(at.end - start)
    : written;
  const afterComma = endWithComma(text, element.end);
  const insert = afterComma > element.end ? ` ${copy},` : `, ${copy}`;

  return { file, start: afterComma, end: afterComma, text: insert, rank };
}

export function elementPatches(ts, context) {
  const elements = elementsAt(ts, context);
  if (context.op.op === 'remove') {
    return elements.map(removal);
  }

  const change = changedNumber(context.entry, context.op.value);

  return change ? elements.map((found) => copying(found, change, ts)).filter(Boolean) : [];
}
