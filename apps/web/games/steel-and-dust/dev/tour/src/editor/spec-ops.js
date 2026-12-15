// an edit of a mission as it is written (its spec) is a list of steps, each on one entry of one of a
// zone's lists: `set` one field of it (`path`, [] for an entry that is a bare number; a `null`
// value takes the field away), `remove` it, or `copy` it (`value`, the copy, goes in after it).
// The tour plays them on its copy of the spec and the dev server writes the same steps into the
// mission's files, so both read them here

export const EDITABLE_LISTS = [
  'dress',
  'covers',
  'platforms',
  'breakables',
  'fences',
  'blocks',
  'backs',
];

export function entryAt(spec, { zone, list, index }) {
  return spec.zones[zone]?.[list]?.[index];
}

export function valueAt(entry, path) {
  return path.reduce((value, key) => value?.[key], entry);
}

function setInArray(array, key, value) {
  const copy = [...array];
  if (value !== null) {
    copy[key] = value;
    return copy;
  }

  if (key !== copy.length - 1) {
    throw new Error(`Only the last field of a list entry can be taken away, not field ${key}.`);
  }

  copy.length = key;

  return copy;
}

function setInObject(object, key, value) {
  const copy = { ...object };
  if (value === null) {
    delete copy[key];
  } else {
    copy[key] = value;
  }

  return copy;
}

export function withValue(entry, path, value) {
  if (path.length === 0) {
    return value;
  }

  const [key, ...deeper] = path;
  const inner = deeper.length ? withValue(entry[key], deeper, value) : value;

  return Array.isArray(entry) ? setInArray(entry, key, inner) : setInObject(entry, key, inner);
}

function editedList(list, op) {
  const copy = [...list];
  if (op.op === 'set') {
    copy[op.index] = withValue(copy[op.index], op.path, op.value);
  } else if (op.op === 'remove') {
    copy.splice(op.index, 1);
  } else {
    copy.splice(op.index + 1, 0, op.value);
  }

  return copy;
}

export function applyOp(spec, op) {
  if (entryAt(spec, op) === undefined) {
    throw new Error(`Zone ${op.zone} has no ${op.list} entry ${op.index}.`);
  }

  const zone = spec.zones[op.zone];
  const zones = [...spec.zones];
  zones[op.zone] = { ...zone, [op.list]: editedList(zone[op.list], op) };

  return { ...spec, zones };
}

export function applyOps(spec, ops) {
  return ops.reduce(applyOp, spec);
}

const sameTarget = (first, second) =>
  ['zone', 'list', 'index'].every((key) => first[key] === second[key]) &&
  first.path.join('/') === second.path.join('/');

// a run of moves of one field (a drag, then nudges) is written as its last; a step between them
// that removes or copies an entry may move the indices, so only steps side by side are joined
export function joinSteps(ops) {
  return ops.reduce((joined, op) => {
    const last = joined[joined.length - 1];
    if (last?.op === 'set' && op.op === 'set' && sameTarget(last, op)) {
      joined[joined.length - 1] = op;
    } else {
      joined.push(op);
    }

    return joined;
  }, []);
}

// the spec an edit was made on, told apart from any other by its text, so a save is refused once
// the mission's files have changed under the tour (FNV-1a over the spec as JSON)
export function specFingerprint(spec) {
  const text = JSON.stringify(spec);
  let hash = 0x811c9dc5;
  for (let i = 0; i < text.length; i++) {
    hash = Math.imul(hash ^ text.charCodeAt(i), 0x01000193) >>> 0;
  }

  return `${text.length}-${hash.toString(16)}`;
}
