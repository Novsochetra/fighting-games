import http from 'node:http';
import { once } from 'node:events';
import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { sendRequest, startTestServer } from '../support/test-server.js';

const SECRET = '0123456789abcdef0123456789abcdef';
const PAGE = '<!doctype html><title>Wallpapers</title><p>ផ្ទាំងរូបភាព</p>';

let fileStore;
let server;
let status;

beforeEach(async () => {
  status = 200;
  fileStore = http.createServer((request, response) => {
    const found = request.url === `/shared/${SECRET}/index.html`;
    response.writeHead(found ? status : 403).end(found ? PAGE : 'AccessDenied');
  });
  fileStore.listen(0, '127.0.0.1');
  await once(fileStore, 'listening');

  const { port } = fileStore.address();
  server = await startTestServer({
    storage: { urlOf: (key) => `http://127.0.0.1:${port}/${key}` },
    serveFiles: (request, response) => response.writeHead(200).end('the arcade'),
  });
});

afterEach(async () => {
  await server.close();
  fileStore.closeAllConnections();
  fileStore.close();
});

const open = (path, options) => sendRequest(server.port, { path, ...options });

describe('shared pages', () => {
  it.each([`/shared/${SECRET}`, `/shared/${SECRET}/`, `/shared/${SECRET}?from=chat`])(
    'sends the page kept in the bucket at %s',
    async (path) => {
      const reply = await open(path);

      expect(reply.status).toBe(200);
      expect(reply.text).toBe(PAGE);
      expect(reply.headers['content-type']).toBe('text/html; charset=utf-8');
    },
  );

  it('opens from a link in another site, as a chat is', async () => {
    const headers = { 'Sec-Fetch-Site': 'cross-site', 'Sec-Fetch-Mode': 'navigate' };

    expect((await open(`/shared/${SECRET}`, { headers })).status).toBe(200);
  });

  it('keeps the page out of search engines, caches and referrers', async () => {
    const { headers } = await open(`/shared/${SECRET}`);

    expect(headers['x-robots-tag']).toBe('noindex, nofollow');
    expect(headers['cache-control']).toBe('private, no-store');
    expect(headers['referrer-policy']).toBe('no-referrer');
  });

  it('answers 404 for a secret with no page', async () => {
    expect((await open(`/shared/${'f'.repeat(32)}`)).status).toBe(404);
  });

  it('answers 500 while the file store is down', async () => {
    status = 503;

    expect((await open(`/shared/${SECRET}`)).status).toBe(500);
  });

  it('sends no page to a POST', async () => {
    expect((await open(`/shared/${SECRET}`, { method: 'POST' })).status).toBe(405);
  });

  it.each(['/shared', '/shared/', '/shared/short', `/shared/${SECRET}/live.zip`])(
    'leaves %s to the arcade files',
    async (path) => {
      expect((await open(path)).text).toBe('the arcade');
    },
  );
});

describe('shared pages without file storage', () => {
  it('leaves the address to the arcade files', async () => {
    await server.close();
    server = await startTestServer({
      serveFiles: (request, response) => response.writeHead(200).end('the arcade'),
    });

    expect((await open(`/shared/${SECRET}`)).text).toBe('the arcade');
  });
});
