import { readJsonBody } from '../http/read-json-body.js';
import { sendForbidden, sendJson, sendJsonError } from '../http-responses.js';
import { isFromOwnPage } from '../security/request-origin.js';
import { readSceneEdits } from './scene/read-scene-edits.js';
import { writeSceneEdits } from './scene/write-scene-edits.js';

export const DEV_SCENE_PATH = '/api/dev/scene';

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

// it writes source files on this computer, so only npm run dev may ever answer it
export function createDevRoutes({ gamesRoot, format }) {
  return [{ path: DEV_SCENE_PATH, handlers: createSceneApi({ gamesRoot, format }) }];
}
