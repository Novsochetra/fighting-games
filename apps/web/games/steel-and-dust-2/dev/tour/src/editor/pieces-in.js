import { nameOf, tagOf } from './describe.js';
import { rebuildThings, specFor, zoneLabels } from './editor.js';

const MOST_NAMED = 12;

const overlaps = (box, area) =>
  box.left < area.left + area.width &&
  box.left + box.width > area.left &&
  box.top < area.top + area.height &&
  box.top + box.height > area.top;

const sizeOf = ({ box }) => box.width * box.height;

function lineOf(editor, { ref }) {
  const spec = specFor(editor, ref.doc);

  return ref.at
    ? nameOf(spec, ref, zoneLabels(editor))
    : `${zoneLabels(editor)[ref.zone]} · ${tagOf(spec, ref)}`;
}

// the smallest first, as a painted layer spans the view and lies under every box
export function piecesIn(editor, area) {
  rebuildThings(editor);
  const found = editor.things.filter(({ box }) => overlaps(box, area));
  const lines = found
    .sort((first, second) => sizeOf(first) - sizeOf(second))
    .map((thing) => lineOf(editor, thing));

  return [...new Set(lines)].slice(0, MOST_NAMED);
}
