import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { missionWait, sceneLoaded, sceneProgress } from '../../../src/render/scene-loaded.js';
import { createLateView } from '../../support/late-images.js';

const heroStrip = (folder) => (src) => src.includes(`sprites/${folder}`);
const game = (hero, mode = 'play') => ({ missionIndex: 0, settings: { hero }, mode });
const firstRoad = (src) => src.includes('backdrops/') && !src.includes('old-grove');
const enemySheet = (src) => src.includes('sprites/enemies/');
const raftHorse = (src) => src.includes('sprites/lake/np-horse');

const onNeakPean = {
  ...game('moss'),
  missionIndex: MISSIONS.findIndex(({ theme }) => theme === 'neakPean'),
};

describe('the scene gate', () => {
  it("waits for the mission's road and the picked Shade's strips", () => {
    const { view, images } = createLateView();
    expect(sceneLoaded(view, game('moss'))).toBe(false);
    images.loadWhere((src) => !heroStrip('hero/')(src));
    expect(sceneLoaded(view, game('moss'))).toBe(false);
    images.loadAll();
    expect(sceneLoaded(view, game('moss'))).toBe(true);
  });

  it("loads only the picked Shade's strips, and another's once it is picked", () => {
    const { view, images } = createLateView();
    sceneLoaded(view, game('moss'));
    expect(images.waiting().filter(heroStrip('heroes/'))).toEqual([]);
    images.loadAll();
    expect(sceneLoaded(view, game('blue'))).toBe(false);
    expect(Object.keys(view.heroSheets)).toEqual(['blue']);
    images.loadAll();
    expect(sceneLoaded(view, game('blue'))).toBe(true);
  });

  it("waits for the sheets of every enemy its road can call, and the next road's only after", () => {
    const { view, images } = createLateView();
    expect(sceneLoaded(view, game('moss'))).toBe(false);
    images.loadWhere((src) => !enemySheet(src));
    expect(sceneLoaded(view, game('moss'))).toBe(false);
    const asked = images.waiting().filter(enemySheet);
    expect(asked.map((src) => src.replace(/.*\//, '')).sort()).toEqual([
      'cutter.png',
      'khan.png',
      'raider.png',
      'scavenger.png',
    ]);
    images.loadAll();
    expect(sceneLoaded(view, game('moss'))).toBe(true);
    expect(
      images
        .waiting()
        .filter(enemySheet)
        .map((src) => src.replace(/.*\//, '')),
    ).toEqual(['jackal.png', 'slinger.png', 'colossus.png']);
  });

  it('waits for the sheets that its road alone draws, and goes on where one fails to load', () => {
    const { view, images } = createLateView();
    sceneLoaded(view, onNeakPean);
    images.loadWhere((src) => !raftHorse(src));

    expect(images.waiting().filter(raftHorse).length).toBeGreaterThan(0);
    expect(sceneLoaded(view, onNeakPean)).toBe(false);

    images.failAll();

    expect(sceneLoaded(view, onNeakPean)).toBe(true);
  });

  it('lets the game go on when a Shade fails to load, but never draws from its strips', () => {
    const { view, images } = createLateView();
    sceneLoaded(view, game('antler'));
    images.loadWhere((src) => !heroStrip('heroes/antler/')(src));
    images.failAll();
    expect(sceneLoaded(view, game('antler'))).toBe(true);
    expect(view.heroSheets.antler.ready).toBe(false);
  });
});

describe("the loading screen's share of the scene", () => {
  // Pine Ridge is a back plate, a near strip, its ground and its cliff, and four enemy sheets (three
  // raiders and Gravel Khan); a Shade has 23 strips
  it('counts each layer of the road, each enemy sheet and each strip of the Shade once', () => {
    const { view, images } = createLateView();
    expect(sceneProgress(view, game('moss'))).toBe(0);
    images.loadWhere(firstRoad);
    expect(sceneProgress(view, game('moss'))).toBe(4 / 31);
    images.loadWhere(enemySheet);
    expect(sceneProgress(view, game('moss'))).toBe(8 / 31);
    images.loadWhere(heroStrip('hero/'));
    expect(sceneProgress(view, game('moss'))).toBe(1);
  });

  it('counts the sheets that its road alone draws, so it is not full before they are in', () => {
    const { view, images } = createLateView();
    sceneProgress(view, onNeakPean);
    images.loadWhere((src) => !raftHorse(src));

    expect(sceneProgress(view, onNeakPean)).toBeGreaterThan(0.9);
    expect(sceneProgress(view, onNeakPean)).toBeLessThan(1);

    images.loadAll();

    expect(sceneProgress(view, onNeakPean)).toBe(1);
  });

  it('counts a file that failed as in, as the game goes on without it', () => {
    const { view, images } = createLateView();
    sceneProgress(view, game('blue'));
    images.loadWhere((src) => !heroStrip('heroes/blue/')(src));
    expect(sceneProgress(view, game('blue'))).toBe(8 / 31);
    images.failAll();
    expect(sceneProgress(view, game('blue'))).toBe(1);
  });

  it('shows only in play, while the scene is still on its way', () => {
    const { view, images } = createLateView();
    expect(missionWait(view, game('moss', 'title'))).toBeNull();
    expect(missionWait(view, game('moss'))).toBe(0);
    images.loadAll();
    expect(missionWait(view, game('moss'))).toBeNull();
  });
});
