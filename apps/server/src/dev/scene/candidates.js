import { valueAt } from '../../../../web/games/steel-and-dust/dev/tour/src/editor/spec-ops.js';
import { elementPatches } from './element-patches.js';
import { namesOf, nearness } from './entry-shape.js';
import { fieldPatches } from './field-patches.js';
import { numbersIn, sourceOf } from './source-tree.js';

// a field that is a number, set to another number: every place that number is written may be the
// one, and trying each says which is
function numberPatches(ts, { sources, entry, op }) {
  const was = valueAt(entry, op.path);
  const wanted = namesOf(entry);

  return [...sources].flatMap(([file, { tree }]) =>
    numbersIn(ts, tree, was).map((node) => ({
      file,
      start: node.getStart(tree),
      end: node.end,
      text: sourceOf(op.value),
      rank: nearness(ts, node, wanted),
    })),
  );
}

function patchesFor(ts, context) {
  const { op, entry } = context;
  if (op.op !== 'set') {
    return elementPatches(ts, context);
  }

  const was = valueAt(entry, op.path);

  return typeof was === 'number' && typeof op.value === 'number'
    ? numberPatches(ts, context)
    : fieldPatches(ts, context);
}

// the changes to the files that might make the spec what one step of an edit makes it, nearest the
// entry's name first; trying them says which one does
export function candidatePatches(ts, context) {
  return patchesFor(ts, context).sort((first, second) => first.rank - second.rank);
}
