import { missionAt } from '../../../../src/data/missions/index.js';
import { gameBox } from '../editor/screen-map.js';
import { renderNote, showNoteStatus } from './note-panel.js';
import { copyOf } from './note-picture.js';
import { rideShown } from '../timeline/ride-preview.js';

export const CLOSED = { phase: 'off', from: null, area: null, picture: null, problem: '' };

export function viewOf({ panel, frame, canvas }) {
  return gameBox(panel.layer, frame, canvas);
}

export function show(notes, change) {
  Object.assign(notes, change);
  renderNote(notes.panel, { ...notes, view: viewOf(notes) });
}

// the road is held still and its picture kept as the note opens, so the note shows what was seen
function open(notes) {
  const { panel, game, time } = notes;
  if (game.mode === 'title') {
    showNoteStatus(panel, 'Start a mission first.', 'bad');
    return;
  }

  notes.wasPaused = time.paused;
  time.paused = true;
  notes.refreshPause();

  showNoteStatus(panel, '');
  panel.words.value = '';
  show(notes, {
    ...CLOSED,
    phase: 'drawing',
    picture: copyOf(notes.canvas),
    cameraX: game.camera.x,
    mission: missionAt(game.missionIndex),
    ride: rideShown(game),
  });
  panel.layer.focus({ preventScroll: true });
}

export function close(notes) {
  show(notes, CLOSED);
  notes.time.paused = notes.wasPaused;
  notes.refreshPause();
}

export function toggle(notes) {
  if (notes.phase === 'off') {
    open(notes);
  } else if (notes.phase !== 'saving') {
    close(notes);
  }
}
