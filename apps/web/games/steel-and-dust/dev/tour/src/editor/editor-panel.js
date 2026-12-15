import { nameOf } from './describe.js';
import { canStandBehind, heightPaths } from './moves.js';
import { KINDS } from './object-kinds.js';
import { entryAt, valueAt } from './spec-ops.js';

export function findPanel(doc) {
  const one = (selector) => doc.querySelector(selector);
  const fields = ['x', 'y', 'width', 'behind'].map((name) => [
    name,
    one(`[data-edit-field="${name}"]`),
  ]);
  const buttons = ['toggle', 'undo', 'redo', 'copy', 'remove', 'save', 'discard'].map((name) => [
    name,
    one(`[data-edit="${name}"]`),
  ]);

  return {
    ...Object.fromEntries(buttons),
    fields: Object.fromEntries(fields),
    body: one('[data-edit-body]'),
    name: one('[data-edit-name]'),
    fieldBox: one('[data-edit-fields]'),
    note: one('[data-edit-note]'),
    actions: one('[data-edit-actions]'),
    count: one('[data-edit-count]'),
    list: one('[data-edit-list]'),
    status: one('[data-edit-status]'),
    picks: [...doc.querySelectorAll('[data-pick]')],
    outlines: one('[data-edit-outlines]'),
  };
}

// a field being typed in keeps what is typed until it is left
function fill(input, value, enabled) {
  input.disabled = !enabled;
  if (input.ownerDocument.activeElement !== input) {
    input.value = enabled && value !== undefined && value !== null ? String(value) : '';
  }
}

function showPicked(panel, { spec, ref, zoneLabels }) {
  const entry = ref && entryAt(spec, ref);
  panel.fieldBox.hidden = !entry;
  panel.actions.hidden = !entry;
  if (!entry) {
    panel.name.textContent = 'Nothing picked. Click a piece of the scene.';
    panel.note.textContent = '';
    return;
  }

  const kind = KINDS[ref.list];
  const height = heightPaths(ref, entry);
  panel.name.textContent = `${kind.label}: ${nameOf(spec, ref, zoneLabels)}`;

  fill(panel.fields.x, valueAt(entry, kind.x[0]), true);
  fill(
    panel.fields.y,
    height.paths[0] ? (valueAt(entry, height.paths[0]) ?? 0) : null,
    height.paths.length > 0,
  );
  fill(panel.fields.width, kind.width ? valueAt(entry, kind.width) : null, Boolean(kind.width));

  panel.fields.behind.disabled = !canStandBehind(spec, ref);
  panel.fields.behind.checked = ref.list === 'dress' && entry[2] === 'behind';
  panel.copy.disabled = kind.x.length !== 1;

  panel.note.textContent = height.note;
}

function showChanges(panel, { steps, undone, missions }) {
  const count = steps.length;
  const across = missions > 1 ? ` in ${missions} missions` : '';
  panel.count.textContent = count
    ? `${count} change${count === 1 ? '' : 's'}${across} not saved yet.`
    : 'No changes yet.';

  const doc = panel.list.ownerDocument;
  panel.list.replaceChildren(
    ...steps.map((step) => Object.assign(doc.createElement('li'), { textContent: step.label })),
  );
  panel.list.scrollTop = panel.list.scrollHeight;

  panel.undo.disabled = count === 0;
  panel.redo.disabled = undone === 0;
  panel.discard.disabled = count === 0;
  panel.save.disabled = count === 0;
}

export function renderPanel(panel, state) {
  panel.toggle.setAttribute('aria-pressed', String(state.editing));
  panel.toggle.textContent = state.editing ? 'Stop editing' : 'Edit scene';
  panel.body.hidden = !state.editing;
  showPicked(panel, state);
  showChanges(panel, state);
}

export function showStatus(panel, { text, tone = '' }) {
  panel.status.textContent = text;
  panel.status.dataset.tone = tone;
}
