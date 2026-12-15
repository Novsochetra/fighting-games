import { COPY_STEP, KINDS } from './object-kinds.js';
import { applyOp, entryAt, valueAt, withValue } from './spec-ops.js';

// `ref` names an entry: { zone, list, index }. A move is (dx, dy) in the world's pixels, dy down
// the screen as the world draws it; a height rises, so it goes the other way

const set = (ref, path, value) => ({ op: 'set', ...ref, path, value });

// a piece of dressing with no height of its own is on the ground; a height of 0 again is taken
// away rather than written, so a piece moved up and back down is as it was
function heightValue(entry, path, value) {
  const last = Array.isArray(entry) && path.length === 1 && path[0] === entry.length - 1;

  return value === 0 && last && path[0] === 2 ? null : value;
}

export function heightPaths(ref, entry) {
  return KINDS[ref.list].height(entry);
}

export function moveOps(spec, ref, { dx, dy }) {
  const entry = entryAt(spec, ref);
  const kind = KINDS[ref.list];
  const along = dx === 0 ? [] : kind.x.map((path) => set(ref, path, valueAt(entry, path) + dx));
  const rise = dy === 0 ? [] : heightPaths(ref, entry).paths;
  const up = rise.map((path) =>
    set(ref, path, heightValue(entry, path, (valueAt(entry, path) ?? 0) - dy)),
  );

  return [...along, ...up];
}

export function canCopy(ref) {
  return KINDS[ref.list].x.length === 1;
}

// a copy is the entry with its place moved on, and lifted with a set of its height if it was
// dragged up too, as the dev server writes a copy as a new entry that differs only in its place
export function copyOps(spec, ref, { dx = COPY_STEP, dy = 0 } = {}) {
  const entry = entryAt(spec, ref);
  const [path] = KINDS[ref.list].x;
  const copy = { op: 'copy', ...ref, value: withValue(entry, path, valueAt(entry, path) + dx) };
  const copied = { ...ref, index: ref.index + 1 };
  const lifted = dy === 0 ? [] : moveOps(applyOp(spec, copy), copied, { dx: 0, dy });

  return [copy, ...lifted];
}

export function removeOps(ref) {
  return [{ op: 'remove', ...ref }];
}

// only a piece on the ground with no height of its own may stand behind the others
export function canStandBehind(spec, ref) {
  const where = entryAt(spec, ref)?.[2];

  return ref.list === 'dress' && (where === undefined || where === 0 || where === 'behind');
}

export function behindOps(spec, ref) {
  if (!canStandBehind(spec, ref)) {
    return [];
  }

  const where = entryAt(spec, ref)[2];

  return [set(ref, [2], where === 'behind' ? null : 'behind')];
}

export function fieldOps(spec, ref, { field, value }) {
  const entry = entryAt(spec, ref);
  if (field === 'x') {
    return moveOps(spec, ref, { dx: value - valueAt(entry, KINDS[ref.list].x[0]), dy: 0 });
  }

  if (field === 'y') {
    const [path] = heightPaths(ref, entry).paths;

    return path ? moveOps(spec, ref, { dx: 0, dy: (valueAt(entry, path) ?? 0) - value }) : [];
  }

  const width = KINDS[ref.list].width;

  return width && value > 0 ? [set(ref, width, value)] : [];
}
