// @vitest-environment happy-dom
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { starTarget } from '../../src/hud/inspect/targets.js';
import { homeStar } from '../../src/sim/galaxy.js';
import { DEFAULTS } from '../../src/sim/universe.js';
import { UI } from '../../src/ui.js';

const HOME = homeStar(DEFAULTS);
const starAt = (name, distance) => ({ ...HOME, id: name, name, x: HOME.x + distance });
const NEAR = starAt('Vera', 10);
const FAR = starAt('Xesk', 300);
const OUT = 1.5;
const IN = 0.6;

let ui;

function fakeGame() {
  const between = (from, star) => Math.hypot(star.x - from.x, star.y - from.y, star.z - from.z);

  return {
    mode: 'ship',
    T: 3000,
    planets: [],
    sail: { want: 40, auto: null },
    chart: { isCloseToHere: false, zoom: vi.fn() },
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
    openMap: vi.fn(),
    shutMap: vi.fn(() => (ui.g.mode = 'ship')),
  });
  Object.assign(ui, { pick: vi.fn(), toggle: vi.fn(), setPlay: vi.fn(), send: vi.fn() });
  Object.assign(ui, { land: vi.fn(), toast: vi.fn() });
});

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

  it('comes back to the ship from close to its own star only', () => {
    ui.zoomMap(IN);
    expect(ui.g.chart.zoom).toHaveBeenCalledWith(IN);
    expect(ui.shutMap).not.toHaveBeenCalled();

    ui.g.chart.isCloseToHere = true;
    ui.zoomMap(OUT);
    expect(ui.shutMap).not.toHaveBeenCalled();

    ui.zoomMap(IN);
    expect(ui.shutMap).toHaveBeenCalledTimes(1);
  });
});

describe('going to a star picked on the map', () => {
  beforeEach(() => {
    Object.assign(ui.g, { mode: 'map', leftShip: {} });
  });

  it('is a flight of the ship to a near one', () => {
    ui.depart(NEAR);

    expect(ui.g.sail.auto).toEqual({ star: NEAR, t: 0 });
    expect(ui.g.startWarp).not.toHaveBeenCalled();
  });

  it('is a warp to a far one', () => {
    ui.depart(FAR);

    expect(ui.g.startWarp).toHaveBeenCalled();
    expect(ui.g.sail.auto).toBe(null);
  });

  it('is a warp to a near one for a player who was not in the ship', () => {
    ui.g.leftShip = null;
    ui.depart(NEAR);

    expect(ui.g.startWarp).toHaveBeenCalled();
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
