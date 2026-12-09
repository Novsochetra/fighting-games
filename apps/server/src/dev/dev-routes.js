import { readJsonBody } from '../http/read-json-body.js';
import { sendForbidden, sendJson, sendJsonError } from '../http-responses.js';
import { isFromOwnPage } from '../security/request-origin.js';
import { writeMap } from './write-map.js';

export const DEV_MAPS_PATH = '/api/dev/maps';

// a long road's map is tens of kilobytes; a tile map of a few screens a little more
const MAX_MAP_BYTES = 1024 * 1024;

function createMapsApi({ gamesRoot, format }) {
  async function put(request, response) {
    if (!isFromOwnPage(request.headers)) {
      return sendForbidden(response);
    }

    const body = await readJsonBody(request, MAX_MAP_BYTES);
    const result = body.ok ? await writeMap(gamesRoot, body.value, format) : body;

    return result.ok
      ? sendJson(response, { status: 200, json: JSON.stringify({ saved: true }) })
      : sendJsonError(response, { status: result.status, message: result.message });
  }

  return { PUT: put };
}

// what only npm run dev answers: the map editor saving into the games' own folders on this computer
export function createDevRoutes({ gamesRoot, format }) {
  return [{ path: DEV_MAPS_PATH, handlers: createMapsApi({ gamesRoot, format }) }];
}
