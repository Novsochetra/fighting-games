import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { createDevRoutes, DEV_NOTE_PATH } from '../../src/dev/dev-routes.js';
import { startTestServer } from '../support/test-server.js';

const PNG = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const NOTE = {
  title: 'Tour note: tree floats',
  description: 'tree floats',
  picture: `data:image/png;base64,${PNG.toString('base64')}`,
};

let server;
let calls;
let answer;

const post = (body, headers = {}) =>
  fetch(`${server.baseUrl}${DEV_NOTE_PATH}`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', Origin: server.baseUrl, ...headers },
    body: JSON.stringify(body),
  });

beforeEach(async () => {
  calls = [];
  answer = async () => '{"key":"SAD-8"}';
  const runTracker = (args) => {
    calls.push(args);

    return answer(args);
  };
  server = await startTestServer({
    devRoutes: createDevRoutes({ gamesRoot: '/none', runTracker }),
  });
});

afterEach(() => server.close());

describe('saving a note of the map tour under npm run dev', () => {
  it('makes a ticket of it with its picture, and answers with the ticket', async () => {
    const response = await post(NOTE);

    expect(response.status).toBe(200);
    expect(await response.json()).toEqual({ key: 'SAD-8', picture: true });
    expect(calls.map(([command]) => command)).toEqual(['create', 'attach']);
  });

  it('says what the tracker said when it refuses', async () => {
    answer = async () => {
      throw new Error('Log in first.');
    };
    const response = await post(NOTE);

    expect(response.status).toBe(502);
    expect((await response.json()).error).toBe('The tracker: Log in first.');
  });

  it('asks the tracker nothing for what is not a note, or for another site', async () => {
    expect((await post({ ...NOTE, picture: 'x' })).status).toBe(400);
    expect((await post(NOTE, { Origin: 'https://other.example' })).status).toBe(403);
    expect(calls).toEqual([]);
  });

  it('is not there outside npm run dev', async () => {
    await server.close();
    server = await startTestServer();

    expect((await post(NOTE)).status).not.toBe(200);
  });
});
