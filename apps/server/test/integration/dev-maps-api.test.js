import { copyFile, mkdir, mkdtemp, readFile, rm, writeFile } from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { createDevRoutes, DEV_MAPS_PATH } from '../../src/dev/dev-routes.js';
import { startTestServer } from '../support/test-server.js';

const REPO_ROOT = path.join(import.meta.dirname, '../../../..');

const MAP = {
  version: 1,
  name: 'Road',
  format: 'arcade-map',
  kit: 'brawler',
  layers: [{ type: 'objects', id: 'props', items: [{ x: 40, kind: 'rock' }] }],
};

let gamesRoot;
let server;
let mapFile;

const put = (body, headers = {}) =>
  fetch(`${server.baseUrl}${DEV_MAPS_PATH}`, {
    method: 'PUT',
    headers: { 'Content-Type': 'application/json', Origin: server.baseUrl, ...headers },
    body: JSON.stringify(body),
  });

beforeEach(async () => {
  gamesRoot = await mkdtemp(path.join(os.tmpdir(), 'arcade-maps-'));
  const maps = path.join(gamesRoot, 'brawler', 'src', 'data', 'maps');
  await mkdir(maps, { recursive: true });
  mapFile = path.join(maps, '01-road.js');
  await writeFile(mapFile, 'export const MAP = {};\n');
  // the map is laid out by the Prettier settings over the file, as in the repo
  await copyFile(
    path.join(REPO_ROOT, '.prettierrc.json'),
    path.join(gamesRoot, '.prettierrc.json'),
  );
});

afterEach(async () => {
  await server?.close();
  await rm(gamesRoot, { recursive: true, force: true });
});

describe('saving a map from the editor under npm run dev', () => {
  beforeEach(async () => {
    server = await startTestServer({ devRoutes: createDevRoutes({ gamesRoot }) });
  });

  it("writes the map into the game's own file, keys in order and laid out by Prettier", async () => {
    const response = await put({ game: 'brawler', file: '01-road.js', map: MAP });

    expect(response.status).toBe(200);
    expect(await readFile(mapFile, 'utf8')).toBe(
      [
        'export const MAP = {',
        "  format: 'arcade-map',",
        '  version: 1,',
        "  kit: 'brawler',",
        "  name: 'Road',",
        "  layers: [{ id: 'props', type: 'objects', items: [{ kind: 'rock', x: 40 }] }],",
        '};',
        '',
      ].join('\n'),
    );
  });

  it('writes nowhere but a map the game already has', async () => {
    const tries = [
      { game: '../brawler', file: '01-road.js' },
      { game: 'brawler', file: '../../main.js' },
      { game: 'brawler', file: '02-new.js' },
      { game: 'other', file: '01-road.js' },
    ];

    for (const where of tries) {
      expect((await put({ ...where, map: MAP })).status, JSON.stringify(where)).toBe(404);
    }

    expect(await readFile(mapFile, 'utf8')).toBe('export const MAP = {};\n');
  });

  it("refuses a map that breaks the format, another game's map and another site", async () => {
    const broken = await put({ game: 'brawler', file: '01-road.js', map: { ...MAP, name: '' } });
    const stranger = await put({ game: 'brawler', file: '01-road.js', map: { ...MAP, kit: 'x' } });
    const elsewhere = await put(
      { game: 'brawler', file: '01-road.js', map: MAP },
      { Origin: 'https://example.test' },
    );

    expect([broken.status, stranger.status, elsewhere.status]).toEqual([422, 422, 403]);
    expect((await broken.json()).error).toBe('name is missing');
  });
});

describe('the arcade as npm start serves it', () => {
  it('has no way to save a map', async () => {
    server = await startTestServer({ gamesRoot });

    expect((await put({ game: 'brawler', file: '01-road.js', map: MAP })).status).toBe(405);
  });
});
