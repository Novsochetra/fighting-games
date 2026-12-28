import { readJsonBody } from '../../http/read-json-body.js';
import { sendForbidden, sendJson, sendJsonError } from '../../http-responses.js';
import { isFromOwnPage } from '../../security/request-origin.js';
import { splitRequestTarget } from '../../static-path.js';
import { scanFolder } from '../scan/scan-folder.js';
import { readChecked } from './marks-file.js';
import { readCircle, readScene, readStateChange, readZone } from './read-mark-request.js';

const MAX_BYTES = 16 * 1024;

const answer = (response, value, status = 200) =>
  sendJson(response, { status, json: JSON.stringify(value) });

const ownPageHandler = (read, act) =>
  async function handle(request, response) {
    if (!isFromOwnPage(request.headers)) {
      return sendForbidden(response);
    }

    const body = await readJsonBody(request, MAX_BYTES);
    const result = body.ok ? read(body.value) : body;

    return result.ok
      ? act(result.value, { request, response })
      : sendJsonError(response, { status: result.status, message: result.message });
  };

async function answerFrom(response, act) {
  try {
    return answer(response, await act());
  } catch (error) {
    return sendJsonError(response, { status: 502, message: error.message });
  }
}

export function createMarksApi({ scansRoot, runChecker }) {
  const folderOf = ({ game, scene }) => scanFolder(scansRoot, { game, scene });

  async function get(request, response) {
    const query = new URLSearchParams(splitRequestTarget(request.url).query);
    const place = readScene(Object.fromEntries(query));

    return place.ok
      ? answer(response, await readChecked(folderOf(place.value)))
      : sendJsonError(response, { status: place.status, message: place.message });
  }

  const setState = ({ id, state, ...place }, { response }) =>
    answerFrom(response, async () => {
      await runChecker(['state', folderOf(place), id, state]);

      return readChecked(folderOf(place));
    });

  const circle = ({ zone, box, words, ...place }, { response }) =>
    answerFrom(response, async () => {
      const where = ['--zone', zone, '--box', ...box.map(String)];
      await runChecker(['circle', folderOf(place), ...where, `--words=${words}`]);

      return readChecked(folderOf(place));
    });

  return {
    GET: get,
    PUT: ownPageHandler(readStateChange, setState),
    POST: ownPageHandler(readCircle, circle),
  };
}

export function createCheckApi({ runner }) {
  function start(place, { request, response }) {
    const address = `http://localhost:${request.socket.localPort}`;

    return runner.start({ address, ...place })
      ? answer(response, runner.job(), 202)
      : sendJsonError(response, {
          status: 409,
          message: 'A check is running. Wait for it to end.',
        });
  }

  return {
    GET: async (_request, response) => answer(response, runner.job()),
    POST: ownPageHandler(readZone, start),
  };
}
