// the editor's keys, read while the page around the game has the focus: ⌘ on a Mac, Ctrl elsewhere
const BIG_NUDGE = 8;

const ARROWS = {
  ArrowLeft: [-1, 0],
  ArrowRight: [1, 0],
  ArrowUp: [0, -1],
  ArrowDown: [0, 1],
};

function withCommand(event, actions) {
  const key = event.key.toLowerCase();
  if (key === 'z') {
    return event.shiftKey ? actions.redo() : actions.undo();
  }

  const named = { y: actions.redo, s: actions.save, d: actions.copy }[key];

  return named ? named() : false;
}

function onPicked(event, actions) {
  const arrow = ARROWS[event.key];
  if (arrow) {
    const step = event.shiftKey ? BIG_NUDGE : 1;
    return actions.nudge(arrow[0] * step, arrow[1] * step);
  }

  if (event.key === 'Delete' || event.key === 'Backspace') {
    return actions.remove();
  }

  return event.key === 'b' || event.key === 'B' ? actions.behind() : false;
}

const PANS = { ArrowLeft: -1, ArrowRight: 1 };

// a key typed into a field is the field's, but for the ⌘ ones (save, undo)
export const isTyping = (event) =>
  Boolean(event.target?.matches?.('select, textarea, input:not([type="checkbox"])'));

function whileEditing(event, { picked, actions }) {
  if (event.key === 'Escape') {
    return actions.escape();
  }

  if (event.key === 'Tab') {
    return actions.cycle(event.shiftKey ? -1 : 1);
  }

  if (picked) {
    return onPicked(event, actions);
  }

  return event.key in PANS ? actions.pan(PANS[event.key]) : false;
}

// true when the key was the editor's, so the tour's own keys leave it be
export function editorKey(event, { editing, picked, actions }) {
  const command = event.metaKey || event.ctrlKey;
  if (isTyping(event) && !(editing && command)) {
    return false;
  }

  if ((event.key === 'e' || event.key === 'E') && !command) {
    return actions.toggle();
  }

  if (!editing) {
    return false;
  }

  return command ? withCommand(event, actions) : whileEditing(event, { picked, actions });
}
