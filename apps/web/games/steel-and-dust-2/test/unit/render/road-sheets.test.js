import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { openReleasedRoad, openWholeRoad } from '../../../src/data/missions/road.js';
import { ROAD_SHEETS } from '../../../src/data/road-sheets.js';
import { keepRoadSheets, roadSheetsSettled } from '../../../src/render/road-sheets.js';
import { createLateView } from '../../support/late-images.js';

const ROAD = ['samborPreiKuk', 'bengMealea', 'neakPean', 'pineRidge'];
const OWN = ROAD_SHEETS.neakPean;
const indexOf = (theme) => MISSIONS.findIndex((mission) => mission.theme === theme);

const kindsOf = ({ fxSheets, propSheets, boatSheets, lakeSheets }) => [
  fxSheets,
  propSheets,
  boatSheets,
  lakeSheets,
];

const ownHeld = (view) =>
  kindsOf(view).flatMap(({ images }) => OWN.filter((name) => images[name])).length;

const filesOf = (view) =>
  kindsOf(view).flatMap(({ files }) =>
    OWN.map((name) => files[name]).filter((file) => file !== undefined),
  );

describe('the sheets one road alone draws', () => {
  beforeEach(() => openReleasedRoad(ROAD));
  afterEach(openWholeRoad);

  it.each(Object.entries(ROAD_SHEETS))('are sheets there are, and each once: %s', (_, names) => {
    const { view } = createLateView();
    const kinds = names.map((name) => kindsOf(view).filter(({ files }) => files[name]).length);

    expect(new Set(names).size).toBe(names.length);
    expect(new Set(kinds)).toEqual(new Set([1]));
  });

  it('are none of those asked for as the game starts, but the doors of every road are', () => {
    const { view, images } = createLateView();
    const own = filesOf(view);

    expect(images.waiting().filter((file) => own.includes(file))).toEqual([]);
    expect(Object.keys(view.propSheets.images)).toEqual(
      expect.arrayContaining(['bengMealeaDoorOut', 'neakPeanDoor', 'neakPeanDoorOut']),
    );
  });

  it('are held on that road and the one before it, and let go of on every other', () => {
    const { view, images } = createLateView();
    const heldOn = ROAD.map((theme) => {
      roadSheetsSettled(view, indexOf(theme));
      images.loadAll();

      return ownHeld(view);
    });

    expect(heldOn).toEqual([0, OWN.length, OWN.length, 0]);
  });

  it('keep the clock waiting on that road until they are in, and on the one before it never', () => {
    const { view, images } = createLateView();

    expect(roadSheetsSettled(view, indexOf('bengMealea'))).toBe(true);
    expect(roadSheetsSettled(view, indexOf('neakPean'))).toBe(false);

    images.loadAll();

    expect(roadSheetsSettled(view, indexOf('neakPean'))).toBe(true);
    expect(view.lakeSheets.ready[OWN[0]]).toBe(true);
  });

  it('do not hold the clock for ever where one fails to load', () => {
    const { view, images } = createLateView();
    keepRoadSheets(view, indexOf('neakPean'));
    images.failAll();

    expect(roadSheetsSettled(view, indexOf('neakPean'))).toBe(true);
    expect(view.lakeSheets.ready[OWN[0]]).toBe(false);
  });

  it('are not taken as in when they come after they were let go', () => {
    const { view, images } = createLateView();
    keepRoadSheets(view, indexOf('neakPean'));
    keepRoadSheets(view, indexOf('samborPreiKuk'));
    images.loadAll();

    expect(ownHeld(view)).toBe(0);
    expect(OWN.filter((name) => view.lakeSheets.ready[name])).toEqual([]);
  });
});
