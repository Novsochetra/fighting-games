import { EDITABLE_LISTS } from '../../../../web/games/steel-and-dust-2/dev/tour/src/editor/spec-ops.js';

const GAME_ID = /^[a-z0-9]+(-[a-z0-9]+)*$/;
const KEY = /^[A-Za-z]+$/;
const WORD = /^[\w-]{1,48}$/;
const MOST_OPS = 400;
const MOST_ENTRY_TEXT = 4000;
const OPS = new Set(['set', 'remove', 'copy']);
const THEME = /^[a-z][A-Za-z0-9]{0,40}$/;
// what of a backdrop the tour moves: a zone scene's painted layer, along and up or down
const PLANES = new Set(['layers', 'fronts']);
const LAYER_FIELDS = new Set(['shiftX', 'offsetY']);

const isIndex = (value) => Number.isInteger(value) && value >= 0 && value < 10_000;
const isPathKey = (key) => isIndex(key) || (typeof key === 'string' && KEY.test(key));

function isFieldValue(value) {
  return (
    value === null ||
    typeof value === 'boolean' ||
    (typeof value === 'number' && Number.isFinite(value)) ||
    (typeof value === 'string' && WORD.test(value))
  );
}

function isEntry(value) {
  return value !== null && JSON.stringify(value)?.length <= MOST_ENTRY_TEXT;
}

function isSet(op) {
  const isWritable = isFieldValue(op.value) || (typeof op.value === 'object' && isEntry(op.value));

  return Array.isArray(op.path) && op.path.length <= 3 && op.path.every(isPathKey) && isWritable;
}

function isStep(op) {
  const placed = op && isIndex(op.zone) && isIndex(op.index) && EDITABLE_LISTS.includes(op.list);
  if (!placed || !OPS.has(op.op)) {
    return false;
  }

  if (op.op === 'set') {
    return isSet(op);
  }

  return op.op === 'remove' || isEntry(op.value);
}

function isLayerPlace(at) {
  const [scenes, scene, plane, index, ...rest] = Array.isArray(at) ? at : [];

  return (
    scenes === 'scenes' &&
    WORD.test(scene ?? '') &&
    PLANES.has(plane) &&
    isIndex(index) &&
    !rest.length
  );
}

const isLayerField = (path) =>
  Array.isArray(path) && path.length === 1 && LAYER_FIELDS.has(path[0]);

const isNumberOrNone = (value) =>
  value === null || (typeof value === 'number' && Number.isFinite(value));

function isLayerStep(op) {
  return (
    op?.op === 'set' && isLayerPlace(op.at) && isLayerField(op.path) && isNumberOrNone(op.value)
  );
}

const isSteps = (ops, isOne) =>
  Array.isArray(ops) && ops.length > 0 && ops.length <= MOST_OPS && ops.every(isOne);

function documentOf({ mission, backdrop, ops }) {
  if (isIndex(mission) && backdrop === undefined && isSteps(ops, isStep)) {
    return { mission };
  }

  const isTheme = typeof backdrop === 'string' && THEME.test(backdrop);

  return isTheme && mission === undefined && isSteps(ops, isLayerStep) ? { backdrop } : null;
}

export function readSceneEdits(body) {
  const { game, base, ops } = body ?? {};
  const named = typeof game === 'string' && GAME_ID.test(game);
  const doc = named && typeof base === 'string' && base.length < 64 ? documentOf(body) : null;

  return doc ? { ok: true, value: { game, ...doc, base, ops } } : { ok: false };
}
