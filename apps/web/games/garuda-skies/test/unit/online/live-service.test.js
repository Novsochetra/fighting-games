import { afterEach, describe, expect, it, vi } from 'vitest';
import {
  LIVE_SERVICE_URL,
  arenaAddress,
  askWhoIsFlying,
} from '../../../src/online/live-service.js';

const DEV = { protocol: 'http:', hostname: '192.168.1.20' };
const SITE = { protocol: 'https:', hostname: 'www.khmerarcade.games' };
const ask = { role: 'join', code: 'ABC234', name: 'Red Hawk', look: 3 };

const answering = (body, ok = true) => vi.fn(async () => ({ ok, json: async () => body }));

afterEach(() => vi.unstubAllGlobals());

describe('where the live service is', () => {
  it('is the live service for the site, over https', () => {
    expect(LIVE_SERVICE_URL).toMatch(/^https:\/\//);
  });

  it('is reached by ws from a dev page and by wss from the site', () => {
    const dev = new URL(arenaAddress(DEV, ask));
    const site = new URL(arenaAddress(SITE, ask));

    expect([dev.protocol, dev.host, dev.pathname]).toEqual([
      'ws:',
      '192.168.1.20:8766',
      '/api/arena',
    ]);
    expect([site.protocol, site.host]).toEqual(['wss:', new URL(LIVE_SERVICE_URL).host]);
    expect(Object.fromEntries(site.searchParams)).toEqual({
      game: 'garuda-skies',
      role: 'join',
      code: 'ABC234',
      name: 'Red Hawk',
      look: '3',
    });
  });

  it('sends no code when making a room', () => {
    const address = arenaAddress(SITE, { ...ask, role: 'make', code: undefined });

    expect(new URL(address).searchParams.has('code')).toBe(false);
  });
});

describe('asking who is flying', () => {
  it('gives the number of pilots', async () => {
    const fetch = answering({ pilots: 4 });

    expect(await askWhoIsFlying({ fetch, location: SITE })).toBe(4);
    expect(String(fetch.mock.calls[0][0])).toContain('/api/arena/status?game=garuda-skies');
  });

  it.each([
    ['the server refuses', answering({ pilots: 4 }, false)],
    ['the answer is not a count', answering({ pilots: 'many' })],
    ['the line is down', vi.fn(async () => Promise.reject(new Error('offline')))],
  ])('gives nothing when %s', async (_name, fetch) => {
    expect(await askWhoIsFlying({ fetch, location: SITE })).toBeNull();
  });

  // Safari 14 and Chrome 85 have AbortSignal but not AbortSignal.timeout
  it('still asks on a phone without AbortSignal.timeout', async () => {
    vi.stubGlobal('AbortSignal', class {});

    expect(await askWhoIsFlying({ fetch: answering({ pilots: 4 }), location: SITE })).toBe(4);
  });
});
