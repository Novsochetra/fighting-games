// @vitest-environment happy-dom
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { Inspector } from '../../src/hud/inspect/inspector.js';
import { galaxyAt } from '../../src/sim/galaxy-history.js';
import { galaxyByKey, homeStar } from '../../src/sim/galaxy.js';
import { DEFAULTS } from '../../src/sim/universe.js';

const NOW = 2000;
const star = homeStar(DEFAULTS);
const here = galaxyByKey(DEFAULTS, star.g);
const other = { ...here, key: 'other', name: 'Saria', born: 400 };
const PLACES = new Map([
  [here, { x: 300, y: 300, d: 40 }],
  [other, { x: 700, y: 400, d: 40 }],
]);
const ON_OTHER = { x: 705, y: 402 };

let ui;
let inspector;

const find = (id) => document.getElementById(id);
const titleOf = () => find('info').querySelector('h3').textContent;
const button = (label) =>
  [...find('info').querySelectorAll('button')].find(({ textContent }) => textContent === label);

function fakeMap() {
  const chart = {
    level: 'universe',
    galaxies: [here, other],
    gsel: here,
    gpos: (galaxy) => galaxy,
    stateOf: (galaxy) => galaxyAt(galaxy, NOW),
    selectGalaxy: (galaxy) => (chart.gsel = galaxy),
    setLevel: vi.fn(),
  };

  return {
    mode: 'map',
    T: NOW,
    chart,
    cam: { fov: 50 },
    size: { w: 1440, h: 860 },
    voyage: { farAway: () => 900, isIn: () => false },
    project: (galaxy) => PLACES.get(galaxy),
  };
}

beforeEach(() => {
  document.body.innerHTML =
    '<canvas id="view"></canvas><div id="reticles"></div><aside id="info" hidden><div></div></aside>';
  ui = { g: fakeMap(), s: { star }, off: 0, travelToGalaxy: vi.fn() };
  Object.assign(ui, { pick: vi.fn(), toggle: vi.fn(), hud: 1 });
  inspector = new Inspector({ ui, find });
});

describe('pointing at a galaxy', () => {
  it('frames it with its name, beside the frame of the picked one', () => {
    inspector.point(ON_OTHER);
    inspector.tick(1);

    const hovered = document.querySelector('.reticle.hovered');
    expect(hovered.hidden).toBe(false);
    expect(hovered.textContent).toBe('Saria');
    expect(document.querySelector('.reticle.picked').textContent).toBe(here.name);
    expect(find('view').classList.contains('aimed')).toBe(true);
    expect(find('info').hidden).toBe(true);
  });
});

describe('the thing ahead of the ship', () => {
  const ahead = () => document.querySelector('.reticle.ahead');

  beforeEach(() => {
    ui.ahead = inspector.aimAt(ON_OTHER);
  });

  it('gets a frame with its name', () => {
    inspector.tick(1);

    expect(ahead().hidden).toBe(false);
    expect(ahead().textContent).toBe('Saria');
    expect(inspector.isNaming(ui.ahead.key)).toBe(true);
  });

  it('gets no second frame when it is pointed at', () => {
    inspector.point(ON_OTHER);
    inspector.tick(1);

    expect(document.querySelector('.reticle.hovered').hidden).toBe(false);
    expect(ahead().hidden).toBe(true);
  });

  it('gets no second frame when it is picked', () => {
    inspector.tap(ON_OTHER);
    inspector.tick(1);

    expect(document.querySelector('.reticle.picked').textContent).toBe('Saria');
    expect(ahead().hidden).toBe(true);
  });
});

describe('clicking a galaxy', () => {
  beforeEach(() => {
    inspector.tap(ON_OTHER);
    inspector.tick(1);
  });

  it('opens the panel about it, in place of the other panels', () => {
    expect(titleOf()).toBe('Saria galaxy');
    expect(document.body.classList.contains('informed')).toBe(true);
    expect(ui.toggle).toHaveBeenCalledWith(false);
  });

  it('travels there from the button, or from a second click', () => {
    button('Fly there').click();
    inspector.tap(ON_OTHER);

    expect(ui.travelToGalaxy.mock.calls).toEqual([[other], [other]]);
  });

  it('keeps the same button while the facts change under a finger', () => {
    const before = button('Fly there');
    ui.off = 5;
    inspector.tick(1);

    expect(button('Fly there')).toBe(before);
  });

  it('closes from its button, and when the map does', () => {
    button('Close').click();
    expect(find('info').hidden).toBe(true);

    inspector.tap(ON_OTHER);
    ui.g.mode = 'ground';
    inspector.tick(1);
    expect(inspector.isOpen).toBe(false);
    expect(document.querySelector('.reticle.picked').hidden).toBe(true);
  });
});

describe('clicking empty space', () => {
  it('picks nothing', () => {
    expect(inspector.tap({ x: 1300, y: 90 })).toBe(false);
    expect(inspector.isOpen).toBe(false);
  });
});
