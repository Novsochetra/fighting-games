import { endWithComma, eachNode, numberOf, pastSpaces, sourceOf } from './source-tree.js';

const KEY = /^[A-Za-z_$][\w$]*$/;

function isEntryList(ts, node, entry) {
  const [first, second] = node.elements;

  return (
    node.elements.length === entry.length &&
    first !== undefined &&
    numberOf(ts, first) === entry[0] &&
    (typeof entry[1] !== 'string' || (ts.isStringLiteral(second) && second.text === entry[1]))
  );
}

function propertyOf(ts, node, key) {
  return node.properties.find(
    (property) => ts.isPropertyAssignment(property) && property.name.getText() === key,
  );
}

function stringOf(ts, property) {
  return property && ts.isStringLiteral(property.initializer) ? property.initializer.text : null;
}

// an object entry is found by its place (`at`, a deck) or its `name` (a painted layer), and by its
// `kind` when it has one
function isEntryObject(ts, node, entry) {
  const at = propertyOf(ts, node, 'at');
  const placed = at !== undefined && numberOf(ts, at.initializer) === entry.at;
  const named =
    typeof entry.name === 'string' && stringOf(ts, propertyOf(ts, node, 'name')) === entry.name;
  const kinded =
    typeof entry.kind !== 'string' || stringOf(ts, propertyOf(ts, node, 'kind')) === entry.kind;

  return (placed || named) && kinded;
}

function listPatch({ node, tree }, key, value) {
  const { elements } = node;
  if (key < elements.length && value !== null) {
    return { start: elements[key].getStart(tree), end: elements[key].end, text: sourceOf(value) };
  }

  if (key === elements.length - 1 && key > 0 && value === null) {
    return { start: elements[key - 1].end, end: elements[key].end, text: '' };
  }

  const last = elements[elements.length - 1];

  return key === elements.length && value !== null && last
    ? { start: last.end, end: last.end, text: `, ${sourceOf(value)}` }
    : null;
}

function objectPatch({ ts, node, tree, text }, key, value) {
  const property = propertyOf(ts, node, key);
  if (property && value === null) {
    const end = pastSpaces(text, endWithComma(text, property.end));

    return { start: property.getStart(tree), end, text: '' };
  }

  if (property) {
    const { initializer } = property;

    return { start: initializer.getStart(tree), end: initializer.end, text: sourceOf(value) };
  }

  const last = node.properties[node.properties.length - 1];

  return value !== null && last && KEY.test(key)
    ? { start: last.end, end: last.end, text: `, ${key}: ${sourceOf(value)}` }
    : null;
}

// a field set to a value of another kind, added or taken away (`'behind'` in a piece of dressing,
// a deck's `rise` for its `top`): only an entry written out in full, as a list or an object, can
// take it, and it is changed there
export function fieldPatches(ts, { sources, entry, op }) {
  if (op.path.length !== 1 || !entry || typeof entry !== 'object') {
    return [];
  }

  const [key] = op.path;
  const patches = [];
  for (const [file, { tree, text }] of sources) {
    eachNode(ts, tree, (node) => {
      const found = { ts, node, tree, text };
      let patch = null;
      if (
        Array.isArray(entry) &&
        ts.isArrayLiteralExpression(node) &&
        isEntryList(ts, node, entry)
      ) {
        patch = listPatch(found, key, op.value);
      } else if (ts.isObjectLiteralExpression(node) && isEntryObject(ts, node, entry)) {
        patch = objectPatch(found, String(key), op.value);
      }

      if (patch) {
        patches.push({ file, ...patch, rank: 0 });
      }
    });
  }

  return patches;
}
