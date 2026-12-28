import { MISSIONS } from '../../../../src/data/missions/index.js';
import { startEditing } from './edit-mode.js';
import { showStatus } from './editor-panel.js';
import { keepEditor, keptEditor } from './editor-store.js';
import { notify } from './editor.js';
import { changedDocs, restoreSteps, specOf } from './edit-session.js';
import { docLabel } from './describe.js';
import { showDoc } from './live-mission.js';
import { saveEdits } from './save-edits.js';
import { pickMission } from '../panel.js';

export function keep(context, notice = '') {
  const { editor, live, session, win } = context;
  const { game } = live;
  const view = { mission: game.missionIndex, cameraX: game.camera.x, editing: editor.editing };
  keepEditor(win.sessionStorage, { session, view, notice });
}

export async function save(context) {
  const { panel, session, win } = context;
  showStatus(panel, { text: 'Saving into the game files…' });
  panel.save.disabled = true;

  const { files, failed } = await saveEdits(win.fetch.bind(win), session);

  const problem = failed ? ` ${docLabel(failed.doc)} was not saved: ${failed.message}` : '';
  if (!files.length) {
    showStatus(panel, { text: problem.trim(), tone: 'bad' });
    notify(context.editor);
    return;
  }

  // the tour starts again on the files as written, where it was, with the edits not saved
  keep(context, `Saved ${files.join(', ')}.${problem}`);
  win.location.reload();
}

function lostNote(lost) {
  const docs = lost.map(docLabel).join(', ');

  return lost.length ? ` ${docs}: the edits not saved are gone, as the files changed.` : '';
}

// after a reload the edits not saved come back onto their missions, and the editor where it was
export function restore(context) {
  const { session, live, controls, win } = context;
  const kept = keptEditor(win.sessionStorage);
  if (!kept) {
    return;
  }

  const gone = lostNote(restoreSteps(session, kept.steps));
  changedDocs(session).forEach((doc) => showDoc(live, doc, specOf(session, doc)));

  const text = `${kept.notice ?? ''}${gone}`.trim();
  showStatus(context.panel, { text, tone: gone || text.includes('not saved') ? 'bad' : 'good' });

  if (kept.view?.editing && MISSIONS[kept.view.mission]) {
    pickMission(controls, kept.view.mission);
    context.start();
    startEditing(context, { cameraX: kept.view.cameraX });
  }
}
