import { afterEach, describe, expect, it, vi } from 'vitest';

const importHowler = () => import('../../src/vendor/howler.js');

describe('howler.js as a module', () => {
  afterEach(() => vi.unstubAllGlobals());

  it('gives its player and its settings to whoever imports it', async () => {
    const { Howl, Howler } = await importHowler();

    expect(Howl).toBeTypeOf('function');
    expect(Howler.volume()).toBe(1);
  });

  it('leaves no names of its own on the page', async () => {
    const page = {};
    vi.stubGlobal('window', page);
    vi.resetModules();
    await importHowler();

    expect(Object.keys(page)).toEqual([]);
    expect(globalThis).not.toHaveProperty('Howler');
  });
});
