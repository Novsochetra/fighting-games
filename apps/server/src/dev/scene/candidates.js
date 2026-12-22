import {
  valueAt,
  withValue,
} from '../../../../web/games/steel-and-dust-2/dev/tour/src/editor/spec-ops.js';
import { elementPatches, elementsAt } from './element-patches.js';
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

// an entry made by a helper (`cover(232, 'lintel')`), or a bare number given a height, is written
// out whole in its place, tried after every finer change
const WHOLE = 50;

function wholePatches(ts, context) {
  const written = sourceOf(withValue(context.entry, context.op.path, context.op.value));

  return elementsAt(ts, context).map(({ file, tree, element, rank }) => ({
    file,
    start: element.getStart(tree),
    end: element.end,
    text: written,
    rank: rank + WHOLE,
  }));
}

function patchesFor(ts, context) {
  const { op, entry } = context;
  if (op.op !== 'set') {
    return elementPatches(ts, context);
  }

  const was = valueAt(entry, op.path);
  const finer =
    typeof was === 'number' && typeof op.value === 'number'
      ? numberPatches(ts, context)
      : fieldPatches(ts, context);

  return [...finer, ...wholePatches(ts, context)];
}

// the changes to the files that might make the spec what one step of an edit makes it, nearest the
// entry's name first; trying them says which one does
export function candidatePatches(ts, context) {
  return patchesFor(ts, context).sort((first, second) => first.rank - second.rank);
}
