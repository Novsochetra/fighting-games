import { nameOf } from './describe.js';
import { canCopy, canStandBehind, heightPaths } from './moves.js';
import { KINDS, xPaths } from './object-kinds.js';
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
    yLabel: one('[data-edit-y-label]'),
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

function fillFields(panel, { kind, ref, entry, height }) {
  const [rise] = height.paths;
  fill(panel.fields.x, valueAt(entry, xPaths(ref.list, entry)[0]) ?? 0, true);
  fill(panel.fields.y, rise ? (valueAt(entry, rise) ?? 0) : 0, Boolean(rise || height.becomesList));
  fill(panel.fields.width, kind.width ? valueAt(entry, kind.width) : null, Boolean(kind.width));
  panel.yLabel.textContent = height.down ? 'Down' : 'Rise';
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

  fillFields(panel, { kind, ref, entry, height });

  panel.fields.behind.disabled = !canStandBehind(spec, ref);
  panel.fields.behind.checked = ref.list === 'dress' && entry[2] === 'behind';
  panel.copy.disabled = !canCopy(ref);
  panel.remove.disabled = Boolean(ref.at);

  panel.note.textContent = height.note ?? (ref.at ? 'A painted layer moves as one picture.' : '');
}

function showChanges(panel, { steps, undone, docs }) {
  const count = steps.length;
  const across = docs > 1 ? ` in ${docs} files` : '';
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
  panel.toggle.textContent = state.editing ? 'Stop editing (E)' : 'Edit (E)';
  panel.body.hidden = !state.editing;
  showPicked(panel, state);
  showChanges(panel, state);
}

export function showStatus(panel, { text, tone = '' }) {
  panel.status.textContent = text;
  panel.status.dataset.tone = tone;
}
