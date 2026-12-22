import { beforeEach, describe, expect, it, vi } from 'vitest';
import { WorldStore } from '../../../src/app/world-store.js';
import { buildWorld } from '../../../src/worldgen/build-world.js';

vi.mock('../../../src/worldgen/build-world.js', () => ({ buildWorld: vi.fn() }));
vi.mock('../../../src/sim/terrain.js', () => ({ createTerrain: () => ({}) }));

const built = () => buildWorld.mock.calls.map(([{ world }]) => world);
const settle = () => new Promise((resolve) => setTimeout(resolve));

function storeOf() {
  const hears = { onReady: vi.fn(), onError: vi.fn() };
  const store = new WorldStore({ renderer: { setWorld: vi.fn() }, ...hears });

  return { store, ...hears };
}

async function visit(store, ...worlds) {
  for (const id of worlds) {
    store.want(id);
    await settle();
  }
}

beforeEach(() => {
  buildWorld.mockReset();
  buildWorld.mockImplementation(async ({ world }) => ({ id: world, land: {} }));
});

describe('the worlds that are kept', () => {
  it('shows a world once it is made', async () => {
    const { store, onReady } = storeOf();
    await visit(store, 'tropical');

    expect(store.isReady('tropical')).toBe(true);
    expect(onReady).toHaveBeenCalledOnce();
  });

  it('makes only the last one wanted when a player flips through the maps', async () => {
    const { store, onReady } = storeOf();
    store.want('tropical');
    store.want('angkor');
    store.want('frozen');
    await settle();

    expect(built()).toEqual(['tropical', 'frozen']);
    expect(onReady).toHaveBeenCalledOnce();
    expect(store.isReady('frozen')).toBe(true);
  });

  it('brings back the world before this one without making it again', async () => {
    const { store } = storeOf();
    await visit(store, 'tropical', 'angkor', 'tropical');

    expect(built()).toEqual(['tropical', 'angkor']);
    expect(store.isReady('tropical')).toBe(true);
  });

  it('lets the oldest of three go', async () => {
    const { store } = storeOf();
    await visit(store, 'tropical', 'angkor', 'frozen');

    expect([...store.made.keys()]).toEqual(['angkor', 'frozen']);
  });

  it('tells of a world that could not be made, and can try again', async () => {
    buildWorld.mockRejectedValueOnce(new Error('out of memory'));
    const { store, onError } = storeOf();
    await visit(store, 'tropical');
    expect(onError).toHaveBeenCalledOnce();

    await visit(store, 'tropical');

    expect(store.isReady('tropical')).toBe(true);
  });
});
