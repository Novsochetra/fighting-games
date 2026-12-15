import { MISSIONS } from '../../../../src/data/missions/index.js';
import { startEditing } from './edit-mode.js';
import { showStatus } from './editor-panel.js';
import { keepEditor, keptEditor } from './editor-store.js';
import { notify } from './editor.js';
import { changedMissions, restoreSteps, specOf } from './edit-session.js';
import { showMission } from './live-mission.js';
import { saveEdits } from './save-edits.js';

export function keep(context, notice = '') {
  const { editor, live, session, win } = context;
  const { game } = live;
  const view = { mission: game.missionIndex, cameraX: game.camera.x, editing: editor.editing };
  keepEditor(win.sessionStorage, { session, view, notice });
}

export async function save(context) {
  const { panel, session, win } = context;
  showStatus(panel, { text: 'Saving into the mission files…' });
  panel.save.disabled = true;

  const { files, failed } = await saveEdits(win.fetch.bind(win), session);

  const problem = failed ? ` Mission ${failed.mission + 1} was not saved: ${failed.message}` : '';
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
  const missions = lost.map((mission) => mission + 1).join(', ');

  return lost.length ? ` The edits of mission ${missions} are gone: its files changed.` : '';
}

// after a reload the edits not saved come back onto their missions, and the editor where it was
export function restore(context) {
  const { session, live, controls, win } = context;
  const kept = keptEditor(win.sessionStorage);
  if (!kept) {
    return;
  }

  const gone = lostNote(restoreSteps(session, kept.steps));
  changedMissions(session).forEach((mission) =>
    showMission(live, mission, specOf(session, mission)),
  );

  const text = `${kept.notice ?? ''}${gone}`.trim();
  showStatus(context.panel, { text, tone: gone || text.includes('not saved') ? 'bad' : 'good' });

  if (kept.view?.editing && MISSIONS[kept.view.mission]) {
    controls.mission.value = String(kept.view.mission);
    context.start();
    startEditing(context, { cameraX: kept.view.cameraX });
  }
}
