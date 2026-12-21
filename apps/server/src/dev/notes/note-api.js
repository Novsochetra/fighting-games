import { readJsonBody } from '../../http/read-json-body.js';
import { sendForbidden, sendJson, sendJsonError } from '../../http-responses.js';
import { isFromOwnPage } from '../../security/request-origin.js';
import { fileNote } from './file-note.js';
import { MAX_NOTE_BYTES, readNote } from './read-note.js';

export function createNoteApi({ runTracker }) {
  async function post(request, response) {
    if (!isFromOwnPage(request.headers)) {
      return sendForbidden(response);
    }

    const body = await readJsonBody(request, MAX_NOTE_BYTES);
    if (!body.ok) {
      return sendJsonError(response, { status: body.status, message: body.message });
    }

    const note = readNote(body.value);
    if (!note.ok) {
      return sendJsonError(response, { status: 400, message: 'That is not a note of the tour.' });
    }

    try {
      const filed = await fileNote(note.value, runTracker);

      return sendJson(response, { status: 200, json: JSON.stringify(filed) });
    } catch (error) {
      return sendJsonError(response, { status: 502, message: `The tracker: ${error.message}` });
    }
  }

  return { POST: post };
}
