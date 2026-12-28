import { readJsonBody } from '../http/read-json-body.js';
import { sendForbidden, sendJson, sendJsonError } from '../http-responses.js';
import { SCANS_ROOT } from '../paths.js';
import { isFromOwnPage } from '../security/request-origin.js';
import { createCheckRunner } from './marks/check-runner.js';
import { createCheckerCommand, findChecker } from './marks/checker-command.js';
import { createCheckApi, createMarksApi } from './marks/marks-api.js';
import { createNoteApi } from './notes/note-api.js';
import { createTrackerCommand, findTrackerCommand } from './notes/tracker-command.js';
import { scanScene } from './scan/scan-scene.js';
import { readSceneEdits } from './scene/read-scene-edits.js';
import { writeSceneEdits } from './scene/write-scene-edits.js';

export const DEV_SCENE_PATH = '/api/dev/scene';
export const DEV_NOTE_PATH = '/api/dev/note';
export const DEV_MARKS_PATH = '/api/dev/marks';
export const DEV_CHECK_PATH = '/api/dev/check';

const MAX_EDIT_BYTES = 512 * 1024;

function createSceneApi({ gamesRoot, format }) {
  // one save at a time, so two never read the same files and write over each other
  let queue = Promise.resolve();

  async function save(request) {
    const body = await readJsonBody(request, MAX_EDIT_BYTES);
    if (!body.ok) {
      return body;
    }

    const edits = readSceneEdits(body.value);

    return edits.ok
      ? writeSceneEdits(gamesRoot, edits.value, format)
      : { ok: false, status: 400, message: 'That is not an edit of a scene.' };
  }

  async function put(request, response) {
    if (!isFromOwnPage(request.headers)) {
      return sendForbidden(response);
    }

    const turn = queue.then(() => save(request));
    queue = turn.catch(() => {});
    const result = await turn;

    return result.ok
      ? sendJson(response, {
          status: 200,
          json: JSON.stringify({ saved: true, files: result.files }),
        })
      : sendJsonError(response, { status: result.status, message: result.message });
  }

  return { PUT: put };
}

const ownTracker = () => createTrackerCommand(findTrackerCommand(import.meta.dirname));

const ownChecker = () => createCheckerCommand(findChecker(import.meta.dirname));

function createCheckerRoutes({ scansRoot, scan, runChecker }) {
  const runner = createCheckRunner({ scansRoot, scan, runChecker });

  return [
    { path: DEV_MARKS_PATH, handlers: createMarksApi({ scansRoot, runChecker }) },
    { path: DEV_CHECK_PATH, handlers: createCheckApi({ runner }) },
  ];
}

// it writes source files on this computer and tickets in its user's tracker, so only npm run dev
// may ever answer it
export function createDevRoutes({
  gamesRoot,
  format,
  runTracker = ownTracker(),
  scansRoot = SCANS_ROOT,
  scan = scanScene,
  runChecker = ownChecker(),
}) {
  return [
    { path: DEV_SCENE_PATH, handlers: createSceneApi({ gamesRoot, format }) },
    { path: DEV_NOTE_PATH, handlers: createNoteApi({ runTracker }) },
    ...createCheckerRoutes({ scansRoot, scan, runChecker }),
  ];
}
