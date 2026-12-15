import { COPY_STEP, KINDS, UNWRITTEN_AT_ZERO } from './object-kinds.js';
import { applyOp, entryAt, valueAt, withValue } from './spec-ops.js';

// `ref` names an entry: { doc, zone, list, index } in a mission, or { doc, list, at } by its path in
// a backdrop. A move is (dx, dy) in the world's pixels, dy down the screen as the world draws it

const place = (ref) =>
  ref.at ? { at: ref.at } : { zone: ref.zone, list: ref.list, index: ref.index };

const set = (ref, path, value) => ({ op: 'set', ...place(ref), path, value });

// a height that was not written and is set back to 0 is taken away again, so a thing moved up and
// back down is written as it was: a list entry's last field from the third on, a layer's shift
function heightValue(entry, path, value) {
  if (value !== 0 || path.length !== 1) {
    return value;
  }

  const [key] = path;
  const last = Array.isArray(entry) && key >= 2 && key === entry.length - 1;

  return last || UNWRITTEN_AT_ZERO.has(key) ? null : value;
}

export function heightPaths(ref, entry) {
  return KINDS[ref.list].height(entry);
}

export function moveOps(spec, ref, { dx, dy }) {
  const entry = entryAt(spec, ref);
  const kind = KINDS[ref.list];
  const along = (dx === 0 ? [] : kind.x).map((path) =>
    set(ref, path, heightValue(entry, path, (valueAt(entry, path) ?? 0) + dx)),
  );

  const height = heightPaths(ref, entry);
  const rise = height.down ? dy : -dy;
  const up = (dy === 0 ? [] : height.paths).map((path) =>
    set(ref, path, heightValue(entry, path, (valueAt(entry, path) ?? 0) + rise)),
  );

  return [...along, ...up];
}

export function canCopy(ref) {
  return !ref.at && KINDS[ref.list].x.length === 1;
}

// a copy is the entry with its place moved on, and lifted with a set of its height if it was
// dragged up too, as the dev server writes a copy as a new entry that differs only in its place
export function copyOps(spec, ref, { dx = COPY_STEP, dy = 0 } = {}) {
  const entry = entryAt(spec, ref);
  const [path] = KINDS[ref.list].x;
  const value = withValue(entry, path, valueAt(entry, path) + dx);
  const copy = { op: 'copy', ...place(ref), value };

  const copied = { ...ref, index: ref.index + 1 };
  const lifted = dy === 0 ? [] : moveOps(applyOp(spec, copy), copied, { dx: 0, dy });

  return [copy, ...lifted];
}

export function removeOps(ref) {
  return ref.at ? [] : [{ op: 'remove', ...place(ref) }];
}

// a piece of dressing on the ground may stand behind the others, keeping its height as a lift
export function canStandBehind(spec, ref) {
  const where = entryAt(spec, ref)?.[2];
  const onGround = where === undefined || typeof where === 'number' || where === 'behind';

  return ref.list === 'dress' && onGround;
}

export function behindOps(spec, ref) {
  if (!canStandBehind(spec, ref)) {
    return [];
  }

  const [, , where, lift] = entryAt(spec, ref);
  if (where === 'behind') {
    return lift ? [set(ref, [3], null), set(ref, [2], lift)] : [set(ref, [2], null)];
  }

  return where ? [set(ref, [2], 'behind'), set(ref, [3], where)] : [set(ref, [2], 'behind')];
}

// a field typed in the panel holds the number its entry writes
export function fieldOps(spec, ref, { field, value }) {
  const entry = entryAt(spec, ref);
  if (field === 'x') {
    const now = valueAt(entry, KINDS[ref.list].x[0]) ?? 0;

    return moveOps(spec, ref, { dx: value - now, dy: 0 });
  }

  if (field === 'y') {
    const { paths, down } = heightPaths(ref, entry);
    const now = paths[0] ? (valueAt(entry, paths[0]) ?? 0) : value;

    return moveOps(spec, ref, { dx: 0, dy: down ? value - now : now - value });
  }

  const width = KINDS[ref.list].width;

  return width && value > 0 ? [set(ref, width, value)] : [];
}
