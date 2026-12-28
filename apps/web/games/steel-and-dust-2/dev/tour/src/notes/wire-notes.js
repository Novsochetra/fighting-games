import { isTyping } from '../editor/editor-keys.js';
import { wireDrawing } from './note-drawing.js';
import { findNotePanel, showNoteStatus } from './note-panel.js';
import { markedPicture } from './note-picture.js';
import { CLOSED, close, show, toggle } from './note-state.js';
import { noteTicket, rideTicket } from './note-ticket.js';
import { sendNote } from './send-note.js';

const isNoteKey = ({ key, metaKey, ctrlKey, altKey }) =>
  (key === 'n' || key === 'N') && !metaKey && !ctrlKey && !altKey;

function writtenTicket(notes, words) {
  const { area, mission, cameraX, ride } = notes;
  if (ride) {
    return rideTicket({ mission, words, area, ride });
  }

  const onRoad = { ...area, left: Math.round(cameraX) + area.left };

  return noteTicket({ mission, words, area, cameraX, pieces: notes.piecesIn(onRoad) });
}

function ticketOf(notes, words) {
  const { area } = notes;

  return {
    ...writtenTicket(notes, words),
    picture: markedPicture(notes.picture, area, notes.colors),
  };
}

function savedText({ key, picture, problem }) {
  return picture ? `Saved as ${key}.` : `Saved as ${key}, but without its picture: ${problem}`;
}

async function save(notes) {
  if (notes.phase !== 'writing') {
    return;
  }

  const { panel } = notes;
  const words = panel.words.value.trim();
  if (!words) {
    show(notes, { problem: 'Write a few words first.' });
    return;
  }

  show(notes, { phase: 'saving', problem: '' });
  const result = await sendNote(notes.fetch, ticketOf(notes, words));
  if (!result.saved) {
    show(notes, { phase: 'writing', problem: result.message });
    return;
  }

  const marked = notes.mark({ ...notes }, words);
  close(notes);
  showNoteStatus(panel, savedText(result), result.picture ? 'good' : 'bad');

  const { ok, message } = await marked;
  if (!ok) {
    showNoteStatus(panel, `${savedText(result)} It is not a mark: ${message}`, 'bad');
  }
}

function wireForm(notes) {
  const { panel } = notes;
  panel.open.addEventListener('click', () => toggle(notes));
  panel.cancel.addEventListener('click', () => close(notes));
  panel.form.addEventListener('submit', (event) => {
    event.preventDefault();
    save(notes);
  });
  panel.words.addEventListener('keydown', (event) => {
    if (event.key === 'Enter' && !event.shiftKey && !event.isComposing) {
      event.preventDefault();
      save(notes);
    }
  });
}

function readColors(doc) {
  const style = doc.defaultView.getComputedStyle(doc.documentElement);

  return {
    bright: style.getPropertyValue('--color-cream').trim(),
    dark: style.getPropertyValue('--color-night-deep').trim(),
  };
}

export function wireNotes({ doc, game, frame, tour, piecesIn, mark }) {
  const canvas = frame.contentDocument.getElementById('game');
  const notes = {
    ...CLOSED,
    ...tour,
    ...{ game, frame, canvas, piecesIn, mark },
    panel: findNotePanel(doc),
    colors: readColors(doc),
    fetch: (...request) => doc.defaultView.fetch(...request),
    wasPaused: false,
  };

  wireDrawing(notes);
  wireForm(notes);

  return {
    isOpen: () => notes.phase !== 'off',

    onKey: (event) => {
      const isEscape = event.key === 'Escape' && notes.phase !== 'off';
      if (isEscape || (notes.phase === 'off' && isNoteKey(event) && !isTyping(event))) {
        toggle(notes);
        return true;
      }

      return false;
    },
  };
}
