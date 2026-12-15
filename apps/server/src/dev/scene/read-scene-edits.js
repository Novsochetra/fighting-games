import { EDITABLE_LISTS } from '../../../../web/games/steel-and-dust/dev/tour/src/editor/spec-ops.js';

const GAME_ID = /^[a-z0-9]+(-[a-z0-9]+)*$/;
const KEY = /^[A-Za-z]+$/;
const WORD = /^[\w-]{1,48}$/;
const MOST_OPS = 400;
const MOST_ENTRY_TEXT = 4000;
const OPS = new Set(['set', 'remove', 'copy']);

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
  return (
    Array.isArray(op.path) &&
    op.path.length <= 3 &&
    op.path.every(isPathKey) &&
    isFieldValue(op.value)
  );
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

const isSteps = (ops) =>
  Array.isArray(ops) && ops.length > 0 && ops.length <= MOST_OPS && ops.every(isStep);

export function readSceneEdits(body) {
  const { game, mission, base, ops } = body ?? {};
  const named = typeof game === 'string' && GAME_ID.test(game) && isIndex(mission);
  const valid = named && typeof base === 'string' && base.length < 64 && isSteps(ops);

  return valid ? { ok: true, value: { game, mission, base, ops } } : { ok: false };
}
