import { KINDS, xPaths } from './object-kinds.js';
import { entryAt, valueAt } from './spec-ops.js';

const WALL_FIELDS = ['from', 'to', 'top', 'bottom'];
const HOLLOW_FIELDS = ['from', 'to', 'underside', 'floor'];
const OBJECT_FIELDS = {
  at: 'x',
  top: 'rise',
  rise: 'rise',
  width: 'width',
  shiftX: 'x',
  offsetY: 'down',
};

// a step on a painted layer names it by its path, as a backdrop has no zone lists
const kindOf = (ref) => KINDS[ref.at ? 'layers' : ref.list];

function fieldName(list, path) {
  if (list === 'hollows') {
    return HOLLOW_FIELDS[path[0]] ?? 'field';
  }

  if (list === 'blocks' || list === 'backs') {
    return WALL_FIELDS[path[0]] ?? 'field';
  }

  if (typeof path[0] === 'string') {
    return OBJECT_FIELDS[path[0]] ?? path[0];
  }

  return path.length === 0 || path[0] === 0 ? 'x' : 'rise';
}

const shown = (value) => (value === null || value === undefined ? 'none' : String(value));

// a piece of dressing set behind the others, or brought in front again, says so in words
function changeOf(op, was) {
  if (typeof was === 'string' || typeof op.value === 'string') {
    return op.value === null ? `in front, not ${was}` : `set ${op.value}`;
  }

  return `${fieldName(op.list, op.path)} ${shown(was)} → ${shown(op.value)}`;
}

export function docLabel(doc) {
  return typeof doc === 'number' ? `Mission ${doc + 1}` : `The ${doc} backdrop`;
}

// what a thing is, where: `The Moat · mt-egret`
export function nameOf(spec, ref, zoneLabels) {
  const entry = entryAt(spec, ref);

  const name = kindOf(ref).name(entry);
  if (ref.at) {
    return `${ref.at[1]} scene · ${name}`;
  }

  return `${zoneLabels[ref.zone] ?? `Zone ${ref.zone + 1}`} · ${name}`;
}

// one line for the list of changes, from the spec as it was before the step
export function describeStep(spec, ops, zoneLabels) {
  const [first] = ops;
  const where = nameOf(spec, first, zoneLabels);
  if (first.op === 'remove') {
    return `${where}: deleted`;
  }

  if (first.op === 'copy') {
    return `${where}: copied to x ${shown(valueAt(first.value, xPaths(first.list, first.value)[0]))}`;
  }

  const entry = entryAt(spec, first);
  const changes = ops.map((op) => changeOf(op, valueAt(entry, op.path)));

  return `${where}: ${changes.join(', ')}`;
}

// the tag over the thing picked: its name and where it stands, as its zone's list writes it
export function tagOf(spec, ref) {
  const entry = entryAt(spec, ref);
  const kind = kindOf(ref);
  const x = valueAt(entry, xPaths(ref.list, entry)[0]) ?? 0;
  const { paths, down } = kind.height(entry);
  const rise = paths[0] ? ` · ${down ? 'down' : 'rise'} ${valueAt(entry, paths[0]) ?? 0}` : '';

  return `${kind.name(entry)} · x ${x}${rise}`;
}
