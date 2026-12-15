import { notify, pickThing, rebuildThings } from './editor.js';

const BUTTONS = ['toggle', 'undo', 'redo', 'copy', 'remove', 'save', 'discard'];

// a number typed in a field is kept when the field is left or Enter is pressed; Escape puts back
// what it was
function wireFields(panel, actions) {
  for (const field of ['x', 'y', 'width']) {
    const input = panel.fields[field];
    input.addEventListener('change', () => {
      const value = Number(input.value);
      if (input.value.trim() !== '' && Number.isFinite(value)) {
        actions.setField(field, Math.round(value));
      }

      input.dataset.was = input.value;
    });
    input.addEventListener('focus', () => (input.dataset.was = input.value));
    input.addEventListener('keydown', (event) => {
      if (event.key === 'Escape') {
        input.value = input.dataset.was ?? input.value;
        input.blur();
      }
    });
  }

  panel.fields.behind.addEventListener('change', () => actions.behind());
}

function wirePicks(context) {
  const { panel, editor } = context;
  for (const box of panel.picks) {
    box.addEventListener('change', () => {
      const list = box.dataset.pick;
      if (box.checked) {
        editor.picks.add(list);
      } else {
        editor.picks.delete(list);
      }

      rebuildThings(editor);
      pickThing(editor, editor.picked);
    });
  }

  panel.outlines.addEventListener('change', () => {
    editor.outlines = panel.outlines.checked;
    notify(editor);
  });
}

export function installPanel(context, actions) {
  const { panel } = context;
  for (const name of BUTTONS) {
    panel[name].addEventListener('click', () => actions[name]());
  }

  wireFields(panel, actions);
  wirePicks(context);
}
