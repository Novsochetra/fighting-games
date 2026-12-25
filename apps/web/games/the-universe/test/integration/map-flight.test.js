import { beforeEach, describe, expect, it, vi } from 'vitest';
import { factsOf } from '../../src/hud/inspect/facts.js';
import { galaxyTarget, starTarget } from '../../src/hud/inspect/targets.js';
import { homeStar } from '../../src/sim/galaxy.js';
import { DEFAULTS } from '../../src/sim/universe.js';
import { Quaternion, Vector3 } from '../../src/vendor/three/three.module.min.js';
import { createMapFlight } from '../../src/motion/map-flight.js';
import { createShipView } from '../../src/motion/ship-view.js';
import { Chart, SHIP } from '../../src/view/chart.js';
import { Game } from '../../src/view/game.js';
import { Voyage } from '../../src/view/voyage.js';

const HOME = homeStar(DEFAULTS);
const NOW = 5000;
const FRAME = 1 / 30;
const STILL = { x: 0, y: 0 };

let game;

function openedMap() {
  const opened = Object.assign(Object.create(Game.prototype), {
    mode: 'orbit',
    T: NOW,
    shift: 0,
    time: 0,
    span: 110000,
    opt: { ship: true, shipSpeed: 1 },
    keys: new Set(),
    stick: { x: 0, y: 0 },
    chart: new Chart(),
    camWorld: new Vector3(0, 0, 9000),
    camQuat: new Quaternion(),
    pos: new Vector3(),
    quat: new Quaternion(),
    sail: { speed: 0, roll: 0, lift: 0 },
    near: { add: vi.fn(), remove: vi.fn() },
    ship: { group: { visible: false }, use: vi.fn() },
    onHelm: vi.fn(),
  });
  ['fwd', 'up'].forEach((name) => (opened.sail[name] = new Vector3()));
  ['quat', 'look'].forEach((name) => (opened.sail[name] = new Quaternion()));
  opened.voyage = new Voyage(opened, { paint: vi.fn() });
  opened.voyage.scene = { add: vi.fn(), remove: vi.fn() };
  opened.voyage.load(DEFAULTS, HOME);
  opened.mapFlight = createMapFlight(opened);
  opened.shipView = createShipView(opened.sail);
  opened.chart.u.uNow.value = NOW;
  opened.openMap(DEFAULTS);

  return opened;
}

function fly(seconds, ...keys) {
  keys.forEach((key) => game.keys.add(key));
  for (let i = 0; i < seconds / FRAME; i++) {
    game.mapFlight.fly(FRAME);
    game.chart.camera(FRAME, STILL);
  }

  game.keys.clear();
}

const placeOfShip = () => game.voyage.at.clone();
const farFromHome = () => placeOfShip().distanceTo(new Vector3().copy(HOME));

beforeEach(() => {
  game = openedMap();
});

describe('the ship on the map', () => {
  it('waits at its star until the player flies it', () => {
    fly(1);

    expect(game.adrift).toBe(false);
    expect(game.chart.here).toBe(HOME);
  });

  it('flies where its nose points, with the camera behind it', () => {
    const nose = game.sail.fwd.clone();
    fly(2, 'KeyW');

    const way = placeOfShip().sub(new Vector3().copy(HOME)).normalize();
    expect(way.dot(nose)).toBeCloseTo(1, 3);
    expect(farFromHome()).toBeGreaterThan(10);
    expect(game.adrift).toBe(true);
    expect(game.chart.here.id).toBe(SHIP);
    expect(game.chart.goal.distanceTo(placeOfShip())).toBeCloseTo(0);
  });

  it('stays level, among the stars of the flat galaxy', () => {
    expect(game.sail.fwd.y).toBeCloseTo(0);
  });

  it('turns right with D, and the camera comes round with it', () => {
    const before = game.sail.fwd.clone();
    const cameraBefore = game.chart.heading(new Vector3());
    fly(0.5, 'KeyD');

    const right = before.clone().cross(new Vector3(0, 1, 0));
    expect(game.sail.fwd.dot(right)).toBeGreaterThan(0.3);
    expect(game.chart.heading(new Vector3()).angleTo(cameraBefore)).toBeGreaterThan(0.3);
  });

  it('raises its nose with E and lowers it with X', () => {
    fly(0.4, 'KeyE');
    expect(game.sail.fwd.y).toBeGreaterThan(0.2);

    fly(0.8, 'KeyX');
    expect(game.sail.fwd.y).toBeLessThan(-0.2);
  });

  it('comes to rest when the player lets go', () => {
    fly(1, 'KeyW');
    fly(4);
    const rest = placeOfShip();
    fly(1);

    expect(placeOfShip().distanceTo(rest)).toBe(0);
  });

  it('goes faster the further off the camera is', () => {
    fly(1, 'KeyW');
    const near = farFromHome();

    game = openedMap();
    game.chart.dist = game.chart.want = 90;
    fly(1, 'KeyW');

    expect(farFromHome()).toBeGreaterThan(near * 2);
  });

  it('leaves the camera free to look at another star, until it flies again', () => {
    fly(1, 'KeyW');
    const [other] = game.chart.stars;
    game.chart.select(other);
    fly(0.5);
    expect(game.chart.goal.x).toBe(other.x);

    fly(0.5, 'KeyW');
    expect(game.chart.sel.id).toBe(SHIP);
  });
});

describe('the ship far out', () => {
  it('shows the whole universe once it is out of its galaxy', () => {
    game.chart.setLevel('galaxy');
    game.chart.dist = game.chart.want;
    fly(6, 'KeyW');

    expect(game.chart.level).toBe('universe');
  });

  it('is where the player is, and not at the galaxy it left', () => {
    game.chart.setLevel('universe');
    const { gal } = game.voyage;
    expect(game.voyage.placeInView.distanceTo(game.chart.gpos(gal))).toBe(0);

    fly(1, 'KeyW');
    expect(game.voyage.placeInView.distanceTo(game.voyage.farAt())).toBe(0);
    expect(game.voyage.placeInView.distanceTo(game.chart.gpos(gal))).toBeGreaterThan(0);
  });

  it('flies from one galaxy to the next', () => {
    game.chart.setLevel('universe');
    const home = game.voyage.gal.key;
    const [next] = game.chart.galaxies
      .filter(({ key, born }) => key !== home && born < NOW)
      .sort(
        (one, other) =>
          game.chart.gpos(one).distanceTo(game.voyage.farAt()) -
          game.chart.gpos(other).distanceTo(game.voyage.farAt()),
      );
    game.takeHelm();
    game.voyage.drift(new Vector3(1e-6, 0, 0));

    const way = game.chart.gpos(next).sub(game.voyage.farAt());
    way.applyQuaternion(game.voyage.rot.clone().invert());
    game.voyage.drift(way);

    expect(game.voyage.gal.key).toBe(next.key);
    expect(game.chart.here.g).toBe(next.key);
    expect(game.chart.gsel.key).toBe(next.key);
  });
});

describe('what the panel says of the way flown', () => {
  const ui = () => ({ g: game, s: { star: HOME, systems: {}, home: DEFAULTS }, off: 0 });
  const distanceIn = ({ facts }) => facts.find(({ name }) => name === 'Distance')?.value;

  it('is that you are at your star, until you fly away from it', () => {
    expect(factsOf(ui(), starTarget(HOME)).story).toContain('You are here');
    expect(distanceIn(factsOf(ui(), starTarget(HOME)))).toBeUndefined();

    fly(1, 'KeyW');
    expect(factsOf(ui(), starTarget(HOME)).story).not.toContain('You are here');
    expect(distanceIn(factsOf(ui(), starTarget(HOME)))).toContain('light years');
  });

  it('is that you are in the galaxy you flew to, and not in the one you left', () => {
    const home = game.voyage.gal;
    game.chart.setLevel('universe');
    const next = game.chart.galaxies.find(({ key, born }) => key !== home.key && born < NOW);
    game.takeHelm();
    game.voyage.ratio = 9;
    expect(distanceIn(factsOf(ui(), galaxyTarget(home)))).toContain('light years');

    game.voyage.hop(next);
    game.voyage.at.set(0, 0, 0);
    game.voyage.drift(new Vector3());
    expect(distanceIn(factsOf(ui(), galaxyTarget(next)))).toBe('You are in it');
    expect(distanceIn(factsOf(ui(), galaxyTarget(home)))).toContain('light years');
  });

  it('stays true when the star it left is made anew', () => {
    fly(1, 'KeyW');
    const place = placeOfShip();
    game.voyage.load(DEFAULTS, HOME);

    expect(game.chart.here.id).toBe(SHIP);
    expect(placeOfShip()).toEqual(place);
  });
});

describe('coming closer', () => {
  it('ends at the ship, out in space where it was flown to', () => {
    fly(1, 'KeyW');
    game.chart.goToHere();
    expect(game.chart.isAtHere).toBe(false);

    fly(4);
    expect(game.chart.isAtHere).toBe(true);

    const place = placeOfShip();
    game.closeMap();
    expect(game.mode).toBe('deep');
    expect(placeOfShip()).toEqual(place);
  });

  it('keeps the view as the player left it among the stars', () => {
    fly(1, 'KeyW');
    game.chart.turn(1.2, 0);
    const heading = game.chart.heading(new Vector3());
    game.closeMap();

    const { look, fwd } = game.sail;
    const aim = new Quaternion().setFromUnitVectors(new Vector3(0, 0, 1), fwd);
    game.shipView.follow({ look: STILL, aim, isSteering: false, dt: FRAME });
    expect(new Vector3(0, 0, 1).applyQuaternion(look).angleTo(heading)).toBeLessThan(0.2);
  });

  it('is given up when the player zooms out again', () => {
    fly(1, 'KeyW');
    game.chart.goToHere();
    game.chart.zoom(3);
    fly(4);

    expect(game.chart.isAtHere).toBe(false);
  });
});

describe('a time before the star, reached from the map', () => {
  const back = () => {
    Object.assign(game, { T: 10, look: { ...STILL }, orbit: { yaw: 0, pitch: 0, dist: 1 } });
    vi.spyOn(game, 'leaveGround').mockImplementation(() => {});
    game.moveCamera(FRAME);
  };

  it('brings the ship back to where a flight from a planet finds it', () => {
    game.near.add.mockClear();
    back();

    expect(game.mode).toBe('cosmic');
    expect(game.near.add).toHaveBeenCalledWith(game.ship.group);
    expect(game.voyage.scene.remove).toHaveBeenCalledWith(game.ship.group);
  });
});

describe('a hidden ship', () => {
  it('is not drawn, and flies all the same', () => {
    game.opt.ship = false;
    game.updateShipVisibility();
    expect(game.ship.group.visible).toBe(false);

    fly(1, 'KeyW');
    expect(farFromHome()).toBeGreaterThan(3);
  });

  it('stands on the ground, as the way back to space', () => {
    game.opt.ship = false;
    game.mode = 'ground';
    game.updateShipVisibility();

    expect(game.ship.group.visible).toBe(true);
  });
});
