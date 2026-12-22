import { PartyError } from '../parties/party-error.js';
import { corsHeaders, isAllowedOrigin } from './cross-site.js';
import { readJson } from './read-json.js';
import { sendLiveError, sendLiveJson } from './send.js';

const HEALTH_PATH = '/api/health';

export async function answer({ request, response, live }) {
  const headers = corsHeaders(request.headers, live.origins);
  const { pathname, searchParams } = new URL(request.url ?? '/', 'http://live');

  if (request.method === 'OPTIONS') {
    response.writeHead(204, headers).end();
    return;
  }

  if (request.method === 'GET' && pathname === HEALTH_PATH) {
    sendLiveJson(response, {
      status: 200,
      json: { ok: true, parties: live.partyCount(), padRooms: live.padRoomCount() },
      headers,
    });
    return;
  }

  const route = routeOf({ request, pathname, searchParams, live });
  const refusal = refusalOf({ request, pathname, route, live });
  if (refusal) {
    sendLiveError(response, { ...refusal, headers });
    return;
  }

  await runRoute({ response, route, headers });
}

function routeOf({ request, pathname, searchParams, live }) {
  const read = request.method === 'GET' && live.reads[pathname];
  if (read) {
    return async () => read(searchParams);
  }

  const post = request.method === 'POST' && live.routes[pathname];

  return post ? async () => post(await readJson(request)) : null;
}

function refusalOf({ request, pathname, route, live }) {
  if (!route) {
    return { status: 404, reason: 'not-found' };
  }

  if (!isAllowedOrigin(request.headers, live.origins)) {
    return { status: 403, reason: 'origin' };
  }

  if (!live.allowCall(request, pathname)) {
    return { status: 429, reason: 'slow-down' };
  }

  return null;
}

async function runRoute({ response, route, headers }) {
  try {
    const json = await route();
    sendLiveJson(response, { status: 200, json, headers });
  } catch (error) {
    if (!(error instanceof PartyError)) {
      throw error;
    }

    sendLiveError(response, { status: error.status, reason: error.reason, headers });
  }
}
