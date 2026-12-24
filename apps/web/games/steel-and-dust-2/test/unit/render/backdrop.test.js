import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { backdropSettled, missionRoadLoaded } from '../../../src/render/scene/backdrop.js';
import { createLateView } from '../../support/late-images.js';

const piece = (settled) => ({ settled });
const folderOf = (src) => src.split('/').at(-2);
const backdropFolders = (images) =>
  new Set(
    images
      .waiting()
      .filter((src) => src.includes('backdrops/'))
      .map(folderOf),
  );

describe('backdrop loading', () => {
  it('counts a backdrop settled once every layer, front, the ground and any cliff has', () => {
    const settled = { layers: [piece(true)], fronts: [], ground: piece(true), cliff: null };
    expect(backdropSettled(settled)).toBe(true);
    expect(backdropSettled({ ...settled, cliff: piece(false) })).toBe(false);
    expect(backdropSettled({ ...settled, fronts: [piece(true), piece(false)] })).toBe(false);
    expect(backdropSettled({ ...settled, ground: piece(false) })).toBe(false);
  });

  it('looks through its pictures no more once every one of them is in', () => {
    let looks = 0;
    const watched = {
      get settled() {
        looks += 1;

        return looks > 1;
      },
    };
    const backdrop = { layers: [watched], fronts: [], ground: null, cliff: null };

    expect(backdropSettled(backdrop)).toBe(false);
    expect(backdropSettled(backdrop)).toBe(true);
    expect(backdropSettled(backdrop)).toBe(true);
    expect(looks).toBe(2);
  });

  it("waits for a lake's two strips and every layer and halo of its zone scenes too", () => {
    const settled = { layers: [piece(true)], fronts: [], ground: piece(true), cliff: null };
    const lake = { water: piece(true), front: piece(true) };
    const zoneScenes = {
      byName: { village: { layers: [piece(true)], fronts: [piece(true)] } },
      halo: piece(true),
    };
    expect(backdropSettled({ ...settled, lake, zoneScenes })).toBe(true);
    expect(backdropSettled({ ...settled, lake: { ...lake, front: piece(false) } })).toBe(false);
    const unlit = { ...zoneScenes, halo: piece(false) };
    expect(backdropSettled({ ...settled, zoneScenes: unlit })).toBe(false);
    const village = { layers: [piece(true)], fronts: [piece(false)] };
    expect(
      backdropSettled({ ...settled, zoneScenes: { ...zoneScenes, byName: { village } } }),
    ).toBe(false);
  });

  it("holds a mission until its own road is in, and only then loads the next mission's", () => {
    const { view, images } = createLateView();
    expect(missionRoadLoaded(view, 0)).toBe(false);
    expect(backdropFolders(images)).toEqual(new Set(['pine-ridge']));
    images.loadAll();
    expect(missionRoadLoaded(view, 0)).toBe(true);
    expect(backdropFolders(images)).toEqual(new Set(['old-grove']));
    expect(missionRoadLoaded(view, 1)).toBe(false);
  });

  it('lets go of the roads a run has left, and holds the one it is on and the one it goes to', () => {
    const { view, images } = createLateView();
    for (const mission of [0, 1, 2]) {
      missionRoadLoaded(view, mission);
      images.loadAll();
      missionRoadLoaded(view, mission);
    }

    expect(Object.keys(view.backdrops)).toEqual([MISSIONS[2].theme, MISSIONS[3].theme]);
  });

  it('loads nothing more after the last mission', () => {
    const { view, images } = createLateView();
    missionRoadLoaded(view, MISSIONS.length - 1);
    images.loadAll();
    expect(missionRoadLoaded(view, MISSIONS.length - 1)).toBe(true);
    expect(images.waiting()).toEqual([]);
  });

  it('lets a mission go on over the plain road when its files fail to load', () => {
    const { view, images } = createLateView();
    missionRoadLoaded(view, 3);
    images.failAll();
    expect(missionRoadLoaded(view, 3)).toBe(true);
  });
});
