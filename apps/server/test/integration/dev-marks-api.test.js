import { mkdir, mkdtemp, rm, writeFile } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import path from 'node:path';
import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { createDevRoutes, DEV_CHECK_PATH, DEV_MARKS_PATH } from '../../src/dev/dev-routes.js';
import { startTestServer } from '../support/test-server.js';

const PLACE = { game: 'steel-and-dust-2', scene: 'phnomDa' };
const QUERY = `?${new URLSearchParams(PLACE)}`;
const MARK = { id: 'blur-1', zone: '0', x: 4, y: 5, width: 6, height: 7, state: 'open' };

let server;
let scansRoot;
let folder;
let calls;
let checker;

const send = (method, address, body, headers = {}) =>
  fetch(`${server.baseUrl}${address}`, {
    method,
    headers: { 'Content-Type': 'application/json', Origin: server.baseUrl, ...headers },
    body: body && JSON.stringify(body),
  });

const writeMarks = (marks) =>
  writeFile(
    path.join(folder, 'marks.json'),
    JSON.stringify({ checked: [], notChecked: [], marks }),
  );

beforeEach(async () => {
  scansRoot = await mkdtemp(path.join(tmpdir(), 'marks-'));
  folder = path.join(scansRoot, PLACE.game, PLACE.scene);
  await mkdir(folder, { recursive: true });
  const shot = { zone: '0', x: 320, y: 0 };
  const shots = [
    { ...shot, kind: 'full' },
    { ...shot, kind: 'plain' },
  ];
  await writeFile(path.join(folder, 'scan.json'), JSON.stringify({ shots }));
  await writeMarks([MARK]);

  calls = [];
  checker = async () => '';
  server = await startTestServer({
    devRoutes: createDevRoutes({
      gamesRoot: '/none',
      scansRoot,
      scan: async () => ({ folder }),

      runChecker: (args) => {
        calls.push(args);

        return checker(args);
      },
    }),
  });
});

afterEach(async () => {
  await server.close();
  await rm(scansRoot, { recursive: true, force: true });
});

describe('the marks of a mission under npm run dev', () => {
  it('come with the zones scanned and where the camera stood', async () => {
    const answer = await (await send('GET', DEV_MARKS_PATH + QUERY)).json();

    expect(answer).toMatchObject({ marks: [MARK], scanned: ['0'] });
    expect(answer.stops).toEqual([{ zone: '0', x: 320, y: 0 }]);
  });

  it('are none for a mission never scanned', async () => {
    const query = `?${new URLSearchParams({ ...PLACE, scene: 'koh-rong' })}`;
    const answer = await (await send('GET', DEV_MARKS_PATH + query)).json();

    expect(answer).toMatchObject({ marks: [], scanned: [], stops: [] });
  });

  it('change by the checker alone, and come back as it left them', async () => {
    checker = () => writeMarks([{ ...MARK, state: 'fine' }]);
    const response = await send('PUT', DEV_MARKS_PATH, { ...PLACE, id: MARK.id, state: 'fine' });

    expect(calls).toEqual([['state', folder, MARK.id, 'fine']]);
    expect((await response.json()).marks[0].state).toBe('fine');
  });

  it('take a circle of the user with its zone, box and words', async () => {
    const circle = { ...PLACE, zone: '0', box: [1, 2, 3, 4], words: '--roof floats' };
    await send('POST', DEV_MARKS_PATH, circle);

    const box = ['--box', '1', '2', '3', '4'];
    expect(calls).toEqual([['circle', folder, '--zone', '0', ...box, '--words=--roof floats']]);
  });

  it('say what the checker said when it refuses', async () => {
    checker = async () => Promise.reject(new Error('This mark is gone.'));
    const response = await send('PUT', DEV_MARKS_PATH, { ...PLACE, id: MARK.id, state: 'fixed' });

    expect(response.status).toBe(502);
    expect((await response.json()).error).toBe('This mark is gone.');
  });

  it('stay as they are for another site or a request that is none', async () => {
    const change = { ...PLACE, id: MARK.id, state: 'fixed' };
    const other = { Origin: 'https://other.example' };

    expect((await send('PUT', DEV_MARKS_PATH, change, other)).status).toBe(403);
    expect((await send('PUT', DEV_MARKS_PATH, { ...change, state: 'x' })).status).toBe(400);
    expect(calls).toEqual([]);
  });
});

describe('the check of a zone under npm run dev', () => {
  it('starts, turns a second one away, and says when it is done', async () => {
    let end;
    checker = () => new Promise((resolve) => (end = resolve));
    const place = { ...PLACE, zone: '0' };

    expect((await send('POST', DEV_CHECK_PATH, place)).status).toBe(202);
    expect((await send('POST', DEV_CHECK_PATH, place)).status).toBe(409);

    end();
    await expect
      .poll(async () => (await (await send('GET', DEV_CHECK_PATH)).json()).state)
      .toBe('done');
  });

  it('is not there outside npm run dev', async () => {
    await server.close();
    server = await startTestServer();

    expect((await send('POST', DEV_CHECK_PATH, { ...PLACE, zone: '0' })).status).not.toBe(202);
  });
});
