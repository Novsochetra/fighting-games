import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { FX_SPRITES } from '../../../src/data/fx-sprites.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { openReleasedRoad, openWholeRoad } from '../../../src/data/missions/road.js';
import { ROAD_SHEETS } from '../../../src/data/road-sheets.js';
import { roadSheetsSettled } from '../../../src/render/road-sheets.js';
import { createLateView } from '../../support/late-images.js';

const ROAD = 'preahKhan';
const OWN = ROAD_SHEETS[ROAD];
const indexOf = (theme) => MISSIONS.findIndex((mission) => mission.theme === theme);

const kindsOf = ({ fxSheets, boatSheets, lakeSheets }) => [fxSheets, boatSheets, lakeSheets];
const ownHeld = (view) =>
  kindsOf(view).flatMap(({ images }) => OWN.filter((name) => images[name])).length;

// the next road's are asked for once this one's own are in
function walkOnto({ view, images }, theme) {
  roadSheetsSettled(view, indexOf(theme));
  images.loadAll();
  roadSheetsSettled(view, indexOf(theme));
  images.loadAll();
}

describe("Preah Khan's own strips, boats and things to break", () => {
  beforeAll(() => openReleasedRoad());
  afterAll(() => openWholeRoad());

  it('are sheets there are, and the pot and flames other roads have are none of them', () => {
    const { view } = createLateView();
    const known = kindsOf(view).flatMap(({ files }) => Object.keys(files));

    expect(OWN.filter((name) => !known.includes(name))).toEqual([]);
    expect(OWN).toEqual(
      expect.arrayContaining(['krutFeather', 'elephant', 'elephant.png', 'pkGate', 'pkTorn']),
    );
    expect(OWN.filter((name) => ['pkPot', 'pkFlame', 'pkEmber'].includes(name))).toEqual([]);
    expect(FX_SPRITES.krutFeather).toBeDefined();
  });

  it('are held on that road and the one before it alone', () => {
    const late = createLateView();
    expect(ownHeld(late.view)).toBe(0);

    const heldOn = ['samborPreiKuk', 'bengMealea', 'neakPean', ROAD, 'phnomDa'].map((theme) => {
      walkOnto(late, theme);

      return ownHeld(late.view);
    });

    expect(heldOn).toEqual([0, 0, OWN.length, OWN.length, 0]);
    expect(Object.keys(late.view.fxSheets.images)).toContain('splash');
  });

  it('load the boats as that road starts, wrecks and all, and keep the clock till they are in', () => {
    const { view, images } = createLateView();

    expect(roadSheetsSettled(view, indexOf(ROAD))).toBe(false);
    images.loadAll();

    expect(roadSheetsSettled(view, indexOf(ROAD))).toBe(true);
    expect(Object.keys(view.boatSheets.ready)).toEqual(
      expect.arrayContaining(['elephant', 'elephant.png', 'oxCart', 'oxCartWreck', 'ropeRaft']),
    );
  });
});
