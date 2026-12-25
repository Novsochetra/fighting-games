// @vitest-environment happy-dom
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { starTarget } from '../../src/hud/inspect/targets.js';
import { homeStar } from '../../src/sim/galaxy.js';
import { DEFAULTS } from '../../src/sim/universe.js';
import { UI } from '../../src/ui.js';
import { Chart, SHIP } from '../../src/view/chart.js';

const HOME = homeStar(DEFAULTS);
const starAt = (name, distance) => ({ ...HOME, id: name, name, x: HOME.x + distance });
const NEAR = starAt('Vera', 10);
const FAR = starAt('Xesk', 300);
const OUT = 1.5;
const IN = 0.6;

let ui;

function fakeChart() {
  const chart = { isCloseToHere: false, isComingToHere: false, isAtHere: false, zoom: vi.fn() };
  chart.goToHere = vi.fn(() => (chart.isComingToHere = true));

  return chart;
}

function fakeGame() {
  const between = (from, star) => Math.hypot(star.x - from.x, star.y - from.y, star.z - from.z);

  return {
    mode: 'ship',
    T: 3000,
    planets: [],
    sail: { want: 40, auto: null },
    shipView: { reset: vi.fn() },
    opt: { ship: true },
    chart: fakeChart(),
    startWarp: vi.fn(),
    voyage: {
      star: HOME,
      gal: { key: HOME.g },
      awayFrom: between,
      around: () => [NEAR, FAR].map((star) => ({ q: star, d: between(HOME, star) })),
    },
  };
}

// the whole screen needs a graphics card, so this one has only what the ship and the map touch
beforeEach(() => {
  ui = Object.assign(Object.create(UI.prototype), {
    g: fakeGame(),
    s: { cfg: DEFAULTS, home: DEFAULTS, star: HOME, systems: {}, changes: [] },
    faces: new Map(),
    messages: { forget: vi.fn() },
    inspector: { close: vi.fn() },
    openMap: vi.fn(),
    shutMap: vi.fn(() => (ui.g.mode = 'ship')),
  });
  Object.assign(ui, { pick: vi.fn(), toggle: vi.fn(), setPlay: vi.fn(), send: vi.fn() });
  Object.assign(ui, { land: vi.fn(), toast: vi.fn() });
});

function arriveAtShip() {
  Object.assign(ui.g.chart, { isComingToHere: true, isAtHere: true });
  ui.closeMapOnArrival();
}

describe('one zoom from the ship to the star map', () => {
  it('moves the camera back from the ship, and then opens the map', () => {
    ui.zoomShip(OUT);
    expect(ui.g.sail.want).toBe(60);
    expect(ui.openMap).not.toHaveBeenCalled();

    for (let i = 0; i < 4; i++) {
      ui.zoomShip(OUT);
    }

    expect(ui.openMap).toHaveBeenCalledTimes(1);
    expect(ui.g.sail.want).toBeLessThan(60);
  });

  it('comes back to the ship from close to it only, and first moves the camera in', () => {
    ui.g.mode = 'map';
    ui.zoomMap(IN);
    expect(ui.g.chart.zoom).toHaveBeenCalledWith(IN);

    ui.g.chart.isCloseToHere = true;
    ui.zoomMap(OUT);
    expect(ui.g.chart.goToHere).not.toHaveBeenCalled();

    ui.zoomMap(IN);
    expect(ui.g.chart.goToHere).toHaveBeenCalledTimes(1);
    ui.closeMapOnArrival();
    expect(ui.shutMap).not.toHaveBeenCalled();

    arriveAtShip();
    expect(ui.shutMap).toHaveBeenCalledTimes(1);
  });

  it('has a step for each distance, from anywhere', () => {
    ui.g.chart.setLevel = vi.fn();
    ui.openMap = vi.fn(() => (ui.g.mode = 'map'));

    ui.zoomTo('galaxy');
    expect(ui.openMap).toHaveBeenCalledTimes(1);
    expect(ui.g.chart.setLevel).toHaveBeenCalledWith('galaxy');

    ui.zoomTo('ship');
    expect(ui.g.chart.goToHere).toHaveBeenCalled();
  });
});

describe('the words "You are here"', () => {
  const at = (x) => ({ x, distanceTo: () => 0 });
  const [GALAXY, SHIP_PLACE] = [at(1), at(5)];

  it('stand at the ship among the galaxies, and not at the galaxy it is near', () => {
    ui.writeLabels = vi.fn();
    Object.assign(ui.inspector, { isNaming: () => false, liftOver: () => 0 });
    Object.assign(ui.g, {
      mode: 'map',
      size: { w: 1000, h: 1000 },
      project: ({ x }) => ({ x: x * 100, y: 400 }),
      voyage: { placeInView: SHIP_PLACE },
      chart: {
        level: 'universe',
        isShipOut: true,
        here: { g: 'home' },
        galaxies: [{ key: 'home', name: 'Sador', born: 0 }],
        gpos: () => GALAXY,
        far: { center: at(0) },
        center: at(0),
      },
    });
    ui.labels();

    const [labels] = ui.writeLabels.mock.calls[0];
    expect(labels.find(({ text }) => text === 'You are here').x).toBe(500);
  });
});

describe('the button of the ship', () => {
  it('hides it, and shows it again', () => {
    ui.toggleShip();
    expect(ui.g.opt.ship).toBe(false);

    ui.toggleShip();
    expect(ui.g.opt.ship).toBe(true);
  });
});

describe('going to a star picked on the map', () => {
  beforeEach(() => {
    ui.g.mode = 'map';
  });

  it('is a flight of the ship to a near one, once the camera is with the ship', () => {
    ui.depart(NEAR);
    expect(ui.g.sail.auto).toBe(null);

    arriveAtShip();
    expect(ui.g.sail.auto).toEqual({ star: NEAR, t: 0 });
    expect(ui.g.startWarp).not.toHaveBeenCalled();
  });

  it('starts with the real map, from a ship that waits at its star', () => {
    const chart = new Chart();
    chart.u.uNow.value = ui.g.T;
    chart.open(DEFAULTS, HOME);
    ui.g.chart = chart;
    const away = ({ x, y, z }) => Math.hypot(x - HOME.x, y - HOME.y, z - HOME.z);
    const star = chart.stars.find((found) => away(found) > 10 && away(found) < 30);

    chart.select(star);
    ui.depart(star);
    for (let i = 0; i < 200 && ui.g.mode === 'map'; i++) {
      chart.camera(1 / 30, { x: 0, y: 0 });
      ui.closeMapOnArrival();
    }

    expect(ui.g.sail.auto?.star.id).toBe(star.id);
  });

  it('is forgotten when the player zooms out on the way', () => {
    ui.depart(NEAR);
    ui.g.chart.isComingToHere = false;
    ui.closeMapOnArrival();
    arriveAtShip();

    expect(ui.shutMap).toHaveBeenCalledTimes(1);
    expect(ui.g.sail.auto).toBe(null);
  });

  it('is a warp to a far one', () => {
    ui.depart(FAR);

    expect(ui.g.startWarp).toHaveBeenCalled();
    expect(ui.g.sail.auto).toBe(null);
  });

  it('is measured from the ship, wherever it was flown to', () => {
    Object.assign(ui.g, { adrift: true });
    ui.g.voyage.at = { ...FAR, x: FAR.x - 5 };
    ui.depart(FAR);

    expect(ui.g.startWarp).not.toHaveBeenCalled();
  });
});

describe('the main button among the stars', () => {
  beforeEach(() => {
    ui.g.mode = 'map';
    Object.assign(ui.g.chart, { level: 'stars', sel: FAR });
  });

  it('goes to what the ship points at, before the star that is picked', () => {
    ui.ahead = starTarget(NEAR);
    ui.go2();
    arriveAtShip();

    expect(ui.g.sail.auto).toEqual({ star: NEAR, t: 0 });
    expect(ui.g.startWarp).not.toHaveBeenCalled();
  });

  it('goes to the star that is picked when nothing is ahead', () => {
    ui.ahead = null;
    ui.go2();

    expect(ui.g.startWarp).toHaveBeenCalled();
  });

  it('knows when the player flies the ship, and not looks at a star or a galaxy', () => {
    expect(ui.isAtHelmOnMap).toBe(false);

    ui.g.chart.sel = { id: SHIP };
    expect(ui.isAtHelmOnMap).toBe(true);

    ui.g.chart.level = 'galaxy';
    expect(ui.isAtHelmOnMap).toBe(false);
  });
});

describe('the main button in the ship', () => {
  it('flies to what is ahead, and stops the flight when pressed again', () => {
    ui.ahead = starTarget(NEAR);
    ui.actInShip();
    expect(ui.g.sail.auto).toEqual({ star: NEAR, t: 0 });

    ui.actInShip();
    expect(ui.g.sail.auto).toBe(null);
  });

  it('lands when nothing is ahead', () => {
    ui.ahead = null;
    ui.actInShip();

    expect(ui.land).toHaveBeenCalled();
  });
});

describe('a digit in the ship', () => {
  it('flies to that row of the list of stars', () => {
    ui.goToNumber(2);
    expect(ui.g.sail.auto).toEqual({ star: FAR, t: 0 });
  });

  it('does nothing past the end of the list', () => {
    ui.goToNumber(7);
    expect(ui.g.sail.auto).toBe(null);
  });
});
