import * as THREE from '../vendor/three/three.module.min.js';
import { MURK } from '../art/water-light.js';
import { dipDistance, dipHeight } from '../motion/dive-camera.js';
import { flyStep, jetThrust } from '../motion/fly.js';
import { liftOf } from '../input/lift-keys.js';
import { heightsOf } from '../motion/heights.js';
import { landedState } from '../motion/jetpack.js';
import { lampPower, lightAtDepth, torchTilt } from '../motion/lamp.js';
import { distanceToFollowed, nearPlane } from '../motion/near-plane.js';
import { isUnderWater, swimStep, swimTilt } from '../motion/swim.js';
import { clamp, lerp, smooth, Rng } from '../sim/core.js';
import { regions, nearest } from '../sim/grid.js';
import { roomAround, starPerch } from '../motion/star-perch.js';
import { clearness, murkOf } from '../sim/clear-air.js';
import { LiveWeather } from '../sim/weather.js';
import { biomeName, latTemp } from '../sim/climate.js';
import { AG } from '../sim/life.js';
import { PACK } from '../sim/engine.js';
import { Caves } from '../land/cave/caves.js';
import { bodyLight, easeLight, lightOn, shadeOf, waistOf } from '../land/cave/indoors.js';
import { PatchStore } from '../land/patch/patch-store.js';
import { landingSpots } from '../land/ridge/roads.js';
import { unit } from '../land/vectors.js';
import { mossTint } from '../art/cave-colors.js';
import { caveChase, grownTo } from '../motion/cave-chase.js';
import { stepByWalls, underRoof } from '../motion/cave-walk.js';
import { clearShare } from '../motion/clear-view.js';
import { caveName } from '../land/cave/theme.js';
import { PlanetView, GasView, starColor } from './planet.js';
import { Cosmos, StarView, makeDisk, makeBelt, Dome } from './cosmos.js';
import { helmOf } from '../motion/helm.js';
import { createMapFlight } from '../motion/map-flight.js';
import { createShipView } from '../motion/ship-view.js';
import { Voyage } from './voyage.js';
import { Dawn } from './dawn.js';
import { gasLeft } from './dawn-timeline.js';
import { leanCamera, leanCloser } from './lean.js';
import { createRehearsal } from './rehearsal.js';
import { isSoftPicture } from './soft-picture.js';
import { Flora, propMaterial } from './flora.js';
import { PLANT_BUDGET, plantPace } from './plant-pace.js';
import { SteadyPace } from './steady-pace.js';
import { Fauna, creatureGeometry, creatureMaterial, bodyLength } from './fauna.js';
import { plantGeometry } from './flora.js';
import { Falling } from './falling.js';
import { GRAIN } from './grain.js';
import { Post } from './post.js';
import { HULL_WHITE, PLAIN_WHITE } from '../art/model-colors.js';
import { Astronaut } from './astronaut.js';
import { readySuit } from './suit/suit.js';
import { Chart } from './chart.js';
import { Ship, CORE } from './ship.js';
import { breathEffort, splashStrength, waterState } from '../motion/water-state.js';
import { fallingSeen } from '../motion/falling-seen.js';
import { Spray } from './spray.js';
import { Torch } from './torch.js';
import { hsl } from './planet.js';

const V3 = THREE.Vector3,
  Q = THREE.Quaternion,
  Y = new V3(0, 1, 0);
const SIGHT_UNDER_WATER = 26;
const HAZE_FALL = 0.55;
const WARM_UP_MS = 4;
export const BIRTH = 1000;

const NEAR_A_CAVE = 1.4;
const FAR_VIEW = 90;
const NEAREST_VIEW = 0.12;
const HEAD_ROOM = 0.8;
const CAVES_SEEN = 700;
const CLIFF_EASE = 0.9;
const SAILING = ['ship', 'deep', 'map', 'warp'];
const HANDED_OVER_AT = 110;
const CHASE = 50;

function landingAim(i, { spot, up }) {
  if (spot) {
    return new V3(...spot);
  }

  return i ? new V3(...new Rng(i, 5).dir()) : up.clone();
}

export class Game {
  constructor(canvas) {
    this.canvas = canvas;
    const r = (this.renderer = new THREE.WebGLRenderer({
      canvas,
      antialias: false,
      powerPreference: 'high-performance',
    }));
    r.autoClear = false;
    r.outputColorSpace = THREE.LinearSRGBColorSpace;
    r.debug.checkShaderErrors = !!window.debugShaders;
    this.post = new Post(r);
    this.patches = new PatchStore();
    this.pace = new SteadyPace();
    canvas.addEventListener('webglcontextrestored', () => this.patches.forget());
    this.space = new THREE.Scene();
    this.far = new THREE.Scene();
    this.near = new THREE.Scene();
    this.cam = new THREE.PerspectiveCamera(60, 1, 0.1, 1000);
    this.pos = new V3(0, 0, 250);
    this.quat = new Q();
    this.opt = {
      quality: 1,
      fov: 62,
      exposure: 1,
      bloom: 1,
      walk: 1,
      daySpeed: 1,
      labels: true,
      orbits: true,
      shadows: true,
      plants: 1,
      animals: 40,
      animalSpeed: 1,
      gravity: 1,
      shipSpeed: 1,
      auto: true,
      ship: true,
      suit: 0,
      stripe: 0.075,
      size: 1,
      hull: 0,
      trim: 0.075,
      clouds: 1,
      lamp: true,
      drawFar: 1,
    };
    this.T = 0;
    this.mode = 'cosmic';
    this.focus = -1;
    this.clock = 0;
    this.time = 0;
    this.views = [];
    this.planets = null;
    this.orbit = { yaw: 0.6, pitch: 0.35, dist: 230000, wantDist: 230000 };
    this.keys = new Set();
    this.look = { x: 0, y: 0 };
    this.stick = { x: 0, y: 0 };
    const light = (this.light = {
      uTime: { value: 0 },
      uShadowMap: { value: null },
      uShadowMat: { value: new THREE.Matrix4() },
      uShadowOn: { value: 0 },
      uSkyCol: { value: new V3() },
      uLamp: { value: 0 },
      uFlash: { value: 0 },
      uCover: { value: new THREE.Vector2() },
      uBody: { value: new THREE.Vector4(0, 0, 0, 0) },
      uBeam: { value: new V3() },
      uInner: { value: new V3() },
    });
    this.colors = {
      uSuit: { value: new V3() },
      uStripe: { value: new V3() },
      uHull: { value: new V3() },
      uTrim: { value: new V3() },
    };
    this.paintSuit();
    this.chart = new Chart();
    this.view = { dist: 15, want: 15 };
    this.me = new V3();
    this.shadow = new THREE.WebGLRenderTarget(2048, 2048, {
      depthTexture: new THREE.DepthTexture(2048, 2048),
      depthBuffer: true,
    });
    this.shadow.depthTexture.compareFunction = null;
    light.uShadowMap.value = this.shadow.depthTexture;
    this.sunCam = new THREE.OrthographicCamera(-90, 90, 90, -90, 1, 900);
    this.star = new StarView();
    this.far.add(this.star.group);
    this.weather = new LiveWeather(7);
    this.falling = new Falling();
    this.near.add(this.falling.mesh);
    this.spray = new Spray();
    this.torch = new Torch();
    this.near.add(this.spray.mesh, this.torch.mesh);
    this.ship = new Ship(light, this.colors);
    this.near.add(this.ship.group);
    this.ship.group.visible = false;
    this.sail = {
      rel: new V3(),
      quat: new Q(),
      fwd: new V3(0, 0, 1),
      up: new V3(0, 1, 0),
      speed: 0,
      roll: 0,
      dist: 34,
      want: 34,
      auto: null,
      look: new Q(),
    };
    this.shipView = createShipView(this.sail);
    this.ground = { heading: new V3(1, 0, 0), pitch: 0, vy: 0, fly: false, grounded: true };
    this.now = {
      T: 288,
      cloud: 0,
      rain: 0,
      snow: 0,
      wind: 0,
      dust: 0,
      fog: 0,
      storm: 0,
      e: 0,
      n: 0,
    };
    this.moved = new V3();
    this.wxTick = 0;
    this.flash = 0;
    this.caves = new Caves();
    this.indoors = { sky: 1, sun: 1, glow: [0, 0, 0] };
    this.dome = new Dome(r);
    this.voyage = new Voyage(this, this.dome);
    this.mapFlight = createMapFlight(this);
    this.dawn = new Dawn(this);
    this.lens = 1;
    this.lean = { x: 0, y: 0 };
    this.leanWanted = this.lean;
    this.rehearsal = createRehearsal({
      compile: () => this.compileStory(),
      draw: (time) => this.rehearse(time),
    });
    this.resize();
  }

  resize() {
    const w = innerWidth,
      h = innerHeight,
      ratio = Math.min(devicePixelRatio || 1, 1.5) * this.opt.quality;
    this.size = { w, h };
    this.renderer.setPixelRatio(1);
    this.renderer.setSize(Math.round(w * ratio), Math.round(h * ratio), false);
    this.post.resize(w * ratio, h * ratio, this.opt.quality >= 0.8 ? 4 : 0);
    this.tall = h * ratio;
    this.cam.aspect = w / h;
  }

  get pixels() {
    return this.tall * this.lens;
  }

  compileStory() {
    const { cam, chart, renderer, space } = this;
    readySuit();

    return Promise.all(
      [space, chart.deep, chart.scene].map((scene) => renderer.compileAsync(scene, cam)),
    );
  }

  warmUp() {
    if (this.mode === 'cosmic') {
      this.rehearsal.step();
      this.chart.work(WARM_UP_MS);
    }
  }

  rehearse(time) {
    const now = this.T;
    this.T = time;
    this.post.start({ isSoft: true });
    this.drawSpace(new Q(), 0);
    this.T = now;
  }

  born(m) {
    this.cfg = m.cfg;
    this.end = m.end;
    this.starDef = m.star;
    this.au = 42000 * Math.pow(clamp(1 / Math.sqrt(m.star.lum0), 0.2, 9), 0.86);
    this.star.setKind(m.star);
    this.phase = m.star.kind;
    for (const v of this.views) {
      v.group.removeFromParent();
      v.dispose();
    }

    this.bornFor = m.cfg.seed;
    const deep = this.mode === 'deep';
    if (this.cosmos && !deep) {
      this.dome.mesh.removeFromParent();
      this.space.remove(this.cosmos.group);
      this.cosmos.group.traverse((o) => {
        o.geometry?.dispose();
        o.material?.dispose();
      });
    }

    if (this.disk) {
      this.far.remove(this.disk);
    }

    if (this.lines) {
      this.far.remove(this.lines);
    }

    if (!deep) {
      this.cosmos = new Cosmos(m.seed, m.star);
      this.space.add(this.cosmos.group);
      this.cosmos.group.add(this.dome.mesh);
      this.cosmos.dome = this.dome.mesh;
    }

    this.cosmos.death = m.star.kind === 'dwarf' ? null : m.end;
    this.cosmos.u.uSunC.value.copy(starColor(m.star.temp0));
    if (this.spot) {
      this.voyage.load(this.spot.cfg, this.spot.star);
      this.skyDef = this.voyage.sky;
      if (!deep) {
        this.cosmos.u.uMany.value = this.skyDef.stars;
      }
    }

    if (this.belts) {
      this.far.remove(this.belts);
    }

    this.belts = new THREE.Group();
    this.far.add(this.belts);
    for (const b of m.belts || []) {
      this.belts.add(makeBelt(m.seed, b.dist * this.au, b.width, b.n));
    }

    this.disk = makeDisk(m.seed);
    this.far.add(this.disk);
    this.lines = new THREE.Group();
    this.far.add(this.lines);
    this.crusts = m.crusts;
    this.views = [];
    this.planets = null;
    this.leaveGround();
    if (this.mode === 'cosmic') {
      this.rehearsal.prepare();
    }
  }

  show(m) {
    const first = !this.planets,
      was = this.planets && this.planets[this.focus];
    this.planets = m.planets;
    this.sun = m.star;
    this.simT = m.t;
    if (m.star.phase !== this.phase) {
      this.phase = m.star.phase;
      const alive = m.star.phase === this.starDef.kind;
      this.star.setKind(
        alive ? this.starDef : { kind: m.star.phase, size0: m.star.size, twin: null },
      );
    }

    if (this.focus >= 0 && m.planets[this.focus]?.lost && this.mode !== 'flight') {
      const rest =
        m.planets.find((p) => !p.lost && p.kind !== 'gas') || m.planets.find((p) => !p.lost);
      this.leaveGround();
      this.ship.group.visible = false;
      this.mode = this.mode === 'cosmic' ? 'cosmic' : 'orbit';
      this.focus = -1;
      this.travel = null;
      this.orbit.dist = this.orbit.wantDist = this.span * 2.1;
      this.onLost?.(rest);
    }

    if (first) {
      m.planets.forEach((p, i) => {
        const crust = { ...this.crusts[i], ringSize: p.ring, ring: p.ring, tint: p.tint },
          v =
            p.kind === 'gas'
              ? new GasView(crust, this.light, p.look)
              : new PlanetView(crust, this.light, this.patches);
        this.views.push(v);
        this.far.add(v.group);
        const pts = [];
        for (let k = 0; k <= 160; k++) {
          const a = (k / 160) * 6.28319;
          pts.push(this.track(p, a));
        }

        const line = new THREE.Line(
          new THREE.BufferGeometry().setFromPoints(pts),
          new THREE.LineBasicMaterial({
            color: 0xbfd0e0,
            transparent: true,
            opacity: 0.2,
            depthWrite: false,
          }),
        );
        line.userData.dist = p.dist;
        line.userData.host = p.host;
        this.lines.add(line);
      });
      const span = roomAround(m.planets, this.au, m.star);
      this.span = span;
      this.disk.userData.u.uSize.value = span * 1.15;
      this.renderer.compileAsync(this.far, this.cam).catch(() => {});
      this.compileLand();
    }

    m.planets.forEach((p, i) => {
      const l = this.lines.children[i];
      if (Math.abs(l.userData.dist - p.dist) > 1e-6) {
        l.geometry.setFromPoints(
          Array.from({ length: 161 }, (_, k) => this.track(p, (k / 160) * 6.28319)),
        );
        l.userData.dist = p.dist;
      }
    });
    if (m.life) {
      this.life = m.life;
      const p = m.planets[m.life.planet];
      p.elev = m.life.elev;
      p.env = m.life.env;
      const jumped = this.wxPlanet !== p.i || Math.abs(m.t - this.wxT) > 60;
      this.weather.follow(p, jumped);
      if (jumped) {
        this.wxT = m.t;
      } else if (this.mode !== 'ground') {
        this.weather.step(1);
      }

      this.wxPlanet = p.i;
      if (this.mode === 'ground' && m.life.planet === this.focus) {
        this.fauna.setLife(m.life, p.i);
        this.floraDirty = true;
      }
    }

    if (this.mode !== 'deep' || first || m.done) {
      this.views.forEach((v, i) => {
        if (first || i === this.focus || this.mode !== 'ground') {
          v.update(m.planets[i], { live: i === this.wxPlanet ? this.weather : null });
        }
      });
    }

    if (this.mode === 'ground' && was) {
      this.snap = true;
    }

    if (this.hero && this.mode === 'ground') {
      const u = this.parked.at.clone().normalize(),
        v = this.views[this.focus];
      this.parked.at.copy(u).multiplyScalar(Math.max(v.height(u.x, u.y, u.z), v.seaR || 0) + CORE);
    }
  }

  compileLand() {
    const solid = this.views.find((view) => !(view instanceof GasView));
    if (solid) {
      this.patches.compile(this.renderer, solid.shapes).catch(() => {});
    }
  }

  track(p, a) {
    const r = p.host >= 0 ? p.orbit * this.planets[p.host].radius : p.dist * this.au;

    return new V3(Math.cos(a) * r, Math.sin(a + p.phase) * r * p.incl, Math.sin(a) * r);
  }

  worldAt(i) {
    return this.planets[i] ?? starPerch(this.sun).world;
  }

  groundAt(i) {
    return this.views[i] ?? starPerch(this.sun).ground;
  }

  planetPos(p) {
    if (p.isStar) {
      return new V3();
    }

    return p.host >= 0
      ? this.track(p, p.phase + (this.clock * 0.05) / Math.pow(p.orbit, 1.5)).add(
          this.planetPos(this.planets[p.host]),
        )
      : this.track(p, p.phase + (this.clock * 0.011) / Math.pow((p.dist * this.au) / 42000, 1.5));
  }

  dayLength(p) {
    return clamp(p.day * 300, 60, 1500);
  }

  planetRot(p, clock = this.clock) {
    if (p.isStar) {
      return new Q();
    }

    const a = p.spin + (this.spinAdd?.[p.i] || 0) + (clock * 6.28319) / this.dayLength(p);

    return new Q()
      .setFromAxisAngle(new V3(Math.cos(p.phase), 0, Math.sin(p.phase)), (p.tilt * Math.PI) / 180)
      .multiply(new Q().setFromAxisAngle(Y, a));
  }

  get down() {
    return this.mode === 'ground' || this.mode === 'flight';
  }

  drawShipAlone() {
    const { cam, renderer, ship, sail } = this;

    ship.flat.uSun.value.copy(sail.rel).negate().normalize();
    ship.flat.uSunCol.value.copy(starColor(this.sun.temp)).multiplyScalar(2);
    ship.flat.uCam.value.copy(this.pos);

    cam.near = nearPlane({ height: this.alt, followedDistance: sail.dist, isSailing: true });
    cam.far = 9000;
    cam.updateProjectionMatrix();
    renderer.render(this.near, cam);
  }

  setFocus(i, dist) {
    if (this.mode === 'ground') {
      return;
    }

    if (this.mode === 'ship') {
      if (i >= 0) {
        this.course(i);
      } else {
        this.leaveShip();
      }

      return;
    }

    this.travel = { from: this.targetPos(), d0: this.orbit.dist, t: 0 };
    this.focus = i;
    this.orbit.wantDist = dist ?? (i < 0 ? this.span * 2.1 : this.planets[i].radius * 3.3);
    this.travel.d1 = this.orbit.wantDist;
    if (i >= 0 && dist === undefined) {
      const p = this.planetPos(this.planets[i]);
      this.travel.y0 = this.orbit.yaw;
      let y = Math.atan2(-p.z, -p.x) + 0.75;
      while (y - this.orbit.yaw > Math.PI) {
        y -= 6.28319;
      }

      while (y - this.orbit.yaw < -Math.PI) {
        y += 6.28319;
      }

      this.travel.y1 = y;
      this.travel.p0 = this.orbit.pitch;
      this.travel.p1 = 0.22;
    }
  }

  targetPos() {
    return this.focus < 0 || !this.planets ? new V3() : this.planetPos(this.planets[this.focus]);
  }

  land() {
    if (
      (this.mode !== 'orbit' && this.mode !== 'ship') ||
      this.focus < 0 ||
      this.planets[this.focus].kind === 'gas'
    ) {
      return false;
    }

    const flown = this.mode === 'ship';
    const p = this.planets[this.focus],
      v = this.views[this.focus],
      q = this.planetRot(p).invert();
    const eye = this.camWorld.clone().sub(this.planetPos(p)).applyQuaternion(q),
      up = eye.clone().normalize();
    const sun = this.planetPos(p).negate().normalize().applyQuaternion(q);
    let best = up.clone(),
      score = -9;
    const animals = new Float32Array(regions.n);
    if (this.life && this.life.planet === p.i) {
      for (let k = 0; k < this.life.pack.length; k += PACK) {
        if (this.life.pack[k + 2] === 1 && this.life.pack[k + 4 + AG.habitat] > 0.5) {
          animals[this.life.pack[k + 1]] += 0.35;
        }
      }
    }

    v.settleRidges();
    const spots = v.ridge.ridges ? landingSpots(v.ridge.ridges) : [];
    for (let i = 0; i < 260 + spots.length; i++) {
      const spot = spots[i - 260],
        d = landingAim(i, { spot, up });
      if (d.dot(up) < 0.2) {
        continue;
      }

      const h = v.height(d.x, d.y, d.z),
        t = 0.006,
        h2 = v.height(
          ...d
            .clone()
            .add(new V3(t, 0, 0))
            .normalize()
            .toArray(),
        ),
        above = h - Math.max(v.seaR, 0);
      const s =
        d.dot(up) * 0.9 +
        (v.seaR && above < 1.5 ? -3 : 0) +
        smooth(-0.05, 0.45, d.dot(sun)) * 1.1 +
        Math.min(1.3, animals[nearest(regions, [d.x, d.y, d.z])]) * 1.2 +
        (spot ? NEAR_A_CAVE : 0) -
        Math.min(2.2, Math.abs(h - h2) / 3.5) -
        (latTemp(p, d.y) < 268 ? 0.3 : 0);
      if (s > score) {
        score = s;
        best = d;
      }
    }

    const start = this.opt.start ?? 15;
    this.view.dist = this.view.want = start;
    this.enterGround(p, v, best);
    const look = sun
      .clone()
      .addScaledVector(best, -sun.dot(best))
      .normalize()
      .applyAxisAngle(best, 1.2);
    this.ground.heading.copy(look);
    this.ground.pitch = start < 1.5 ? -0.04 : this.slope(start);
    this.ground.goal = null;
    this.ground.vel = new V3();
    Object.assign(this.ground, { fly: false, swim: false, under: false, dip: 0, vy: 0 });
    const side = new V3().crossVectors(look, best).normalize(),
      site = best
        .clone()
        .multiplyScalar(p.radius)
        .addScaledVector(look, 9)
        .addScaledVector(side, 6)
        .normalize(),
      h = v.height(site.x, site.y, site.z);
    this.hero.face.copy(look);
    this.hero.body.visible = false;
    this.park(site.clone().multiplyScalar(Math.max(h, v.seaR)), side.clone().negate());
    this.ship.use(this.shared);
    this.ship.group.visible = true;
    const from = flown
        ? this.sail.rel.clone().applyQuaternion(q)
        : site
            .clone()
            .multiplyScalar(p.radius + p.relief + 900)
            .addScaledVector(look, -1500),
      turn = flown ? q.clone().multiply(this.sail.quat) : this.facing(site, look);
    if (flown) {
      this.sail.auto = null;
    }

    this.pos.copy(this.stand);
    const end = this.chase(0, true);
    this.flight = {
      a: eye,
      b: end.pos.clone().normalize(),
      high: end.pos.length(),
      goal: end.quat,
      t: 0,
      dur: 5.6,
      q0: this.camQuat.clone().premultiply(q),
      up: true,
      from,
      turn,
    };
    this.mode = 'flight';

    return true;
  }

  enterGround(p, v, at) {
    this.shared = {
      ...v.air,
      ...v.light,
      uWindDir: { value: new V3(1, 0, 0) },
      uWind: { value: 0.4 },
    };
    this.flora = new Flora(this.shared);
    this.fauna = new Fauna(this.shared);
    this.heroLight = {
      uSunCol: { value: new V3() },
      uSkyCol: { value: new V3() },
      uInner: { value: new V3() },
    };
    this.hero = new Astronaut({ ...this.shared, ...this.heroLight }, this.colors);
    this.near.add(this.flora.group, this.fauna.group, this.hero.group);
    this.flora.rockTint.value.copy(v.u.uRockA.value).multiplyScalar(0.9);
    if (this.life && this.life.planet === p.i) {
      this.fauna.setLife(this.life, p.i);
    }

    this.flora.amount = this.opt.plants;
    this.fauna.max = this.opt.animals;
    this.flora.request(v, this.life, at.clone().multiplyScalar(p.radius));
    this.scan = at.clone();
    const h = v.height(at.x, at.y, at.z);
    this.stand = at.clone().multiplyScalar(Math.max(h, v.seaR) + 1.72);
    this.me.copy(this.stand);
    this.fauna.fill(v, this.stand, true);
  }

  leaveGround() {
    if (this.flora) {
      this.near.remove(this.flora.group, this.fauna.group, this.hero.group);
      this.flora.clear();
      this.fauna.clear();
      this.hero.dispose();
      this.flora = this.fauna = this.hero = null;
    }

    this.light.uBody.value.w = 0;
    if (this.mode === 'ground' || this.mode === 'flight') {
      this.mode = 'orbit';
    }

    this.flight = null;
    this.falling.mesh.visible = false;
    this.spray.clear();
    this.torch.mesh.visible = false;
    this.light.uShadowOn.value = 0;
    this.post.final.uniforms.under.value = 0;
    this.light.uLamp.value = 0;
  }

  facing(up, face) {
    const y = up.clone().normalize(),
      z = face.clone().addScaledVector(y, -face.dot(y)).normalize(),
      x = new V3().crossVectors(y, z);

    return new Q().setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, y, z));
  }

  park(at, face) {
    const u = at.clone().normalize();
    this.parked = { at: at.clone().addScaledVector(u, CORE), quat: this.facing(u, face) };
  }

  takeOff() {
    if (this.mode !== 'ground') {
      return;
    }

    const p = this.planets[this.focus],
      rot = this.planetRot(p),
      S = this.sail,
      foot = this.foot();
    if (foot.distanceTo(this.parked.at) > 26) {
      this.park(foot, this.hero.face);
    }

    S.rel.copy(this.parked.at).applyQuaternion(rot);
    S.quat.copy(rot).multiply(this.parked.quat);
    this.aimFrom(S.quat);
    S.speed = 0;
    S.lift = 3.2;
    S.auto = null;
    S.dist = 30;
    S.want = 34;
    S.fwd.addScaledVector(S.up, 0.12).normalize();
    S.look.copy(this.sailAim());
    this.shipView.reset();
    this.blend = {
      pos: this.pos.clone().applyQuaternion(rot),
      quat: rot.clone().multiply(this.quat),
      t: 0,
    };
    const keep = this.focus;
    this.leaveGround();
    this.focus = keep;
    this.mode = 'ship';
    this.ship.group.visible = true;
    this.ship.use({ ...this.views[keep].air, ...this.views[keep].light });
    this.shipFor = keep;
  }

  aimFrom(q) {
    this.sail.fwd.set(0, 0, 1).applyQuaternion(q);
    this.sail.up.set(0, 1, 0).applyQuaternion(q);
  }

  steer(dir, up = Y) {
    const S = this.sail;
    S.fwd.copy(dir).normalize();
    S.up.copy(up);
    if (Math.abs(S.fwd.dot(S.up)) > 0.98) {
      S.up.set(1, 0, 0);
    }

    S.quat.copy(this.sailAim());
    S.look.copy(S.quat);
    this.shipView.reset();
  }

  board(i = this.focus) {
    if (!this.planets || !(this.mode === 'orbit' || this.mode === 'cosmic')) {
      return false;
    }

    const n =
        i >= 0
          ? i
          : Math.max(
              this.planets.length ? 0 : -1,
              this.planets.findIndex((q) => !q.lost),
            ),
      p = this.worldAt(n),
      S = this.sail,
      at =
        p.isStar || (this.focus === n && this.orbit.dist < p.radius * 9)
          ? this.camWorld
              .clone()
              .sub(this.planetPos(p))
              .clampLength(0, p.radius * 9)
          : this.planetPos(p)
              .normalize()
              .multiplyScalar(-p.radius * 5)
              .add(new V3(0, p.radius * 1.2, 0));
    this.focus = n;
    this.travel = null;
    S.rel.copy(at);
    this.steer(at.clone().negate().applyAxisAngle(Y, 0.18));
    S.speed = 0;
    S.auto = null;
    S.lift = 0;
    S.dist = 90;
    S.want = 34;
    this.blend = null;
    this.mode = 'ship';
    this.ship.group.visible = true;
    this.shipFor = null;

    return true;
  }

  shipPlace() {
    const { rel, fwd, up, quat, look } = this.sail;

    return {
      focus: this.focus,
      way: Object.entries({ rel, fwd, up, quat, look }).map(([name, at]) => [name, at.clone()]),
    };
  }

  // the star map is the same sky seen from far off, so the ship waits where it was
  boardAgain() {
    const { focus, way } = this.leftShip;
    if (!this.board(focus) || this.focus !== focus) {
      return;
    }

    way.forEach(([name, at]) => this.sail[name].copy(at));
  }

  leaveShip() {
    if (this.mode !== 'ship') {
      return;
    }

    const S = this.sail,
      r = S.rel.length();
    this.ship.group.visible = false;
    this.mode = 'orbit';
    this.orbit.dist = r;
    this.orbit.wantDist = Math.max(r, this.worldAt(this.focus).radius * 3.3);
    this.orbit.yaw = Math.atan2(S.rel.z, S.rel.x);
    this.orbit.pitch = Math.asin(clamp(S.rel.y / r, -1, 1));
    this.setFocus(-1);
  }

  course(i) {
    this.sail.auto = { i, t: 0 };
  }

  // on the ground the ship is the way back to space, so hiding it does not count there
  updateShipVisibility() {
    if (SAILING.includes(this.mode)) {
      this.ship.group.visible = this.opt.ship;
    } else if (this.down) {
      this.ship.group.visible = true;
    }
  }

  sailAim() {
    return this.lookingAlong(this.sail.fwd, this.sail.up);
  }

  lookingAlong(ahead, up = Y) {
    const x = new V3().crossVectors(up, ahead).normalize(),
      y = new V3().crossVectors(ahead, x);

    return new Q().setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, y, ahead));
  }

  sailOn(dt, L) {
    const S = this.sail,
      P = this.planets;
    const world = S.rel.clone().add(this.planetPos(this.worldAt(this.focus)));
    if (world.length() > this.voyage.span) {
      this.voyage.leave(world);
      this.voyage.fly(dt, L);
      return;
    }

    let best = this.focus,
      bd = 1e12;
    P.forEach((q, i) => {
      if (q.lost) {
        return;
      }

      const d = world.distanceTo(this.planetPos(q)) - q.radius;
      if (
        d < bd * (i === this.focus ? 1.15 : 1) &&
        this.planetPos(q).length() > (this.sun?.size || 0)
      ) {
        bd = d;
        best = i;
      }
    });
    if (best !== this.focus) {
      S.rel.copy(world).sub(this.planetPos(P[best]));
      this.focus = best;
    }

    const p = this.worldAt(this.focus),
      v = this.groundAt(this.focus);
    if (this.shipFor !== this.focus) {
      this.ship.use(p.isStar ? null : { ...v.air, ...v.light });
      this.shipFor = this.focus;
    }

    const rot = this.planetRot(p),
      inv = rot.clone().invert(),
      u = S.rel.clone().applyQuaternion(inv).normalize(),
      ground = Math.max(v.height(u.x, u.y, u.z), v.seaR || 0),
      alt = Math.max(1, S.rel.length() - ground),
      up = S.rel.clone().normalize();
    const { turn, nose, gas, isBoosted } = helmOf(this);
    if (turn || nose || gas) {
      S.auto = null;
    }

    const was = S.fwd.clone(),
      near = smooth(1.3, 0.2, alt / p.radius),
      level = S.up
        .clone()
        .lerp(up, clamp(dt * 1.6 * near))
        .normalize();
    if (near > 0 && S.up.dot(up) > -0.9) {
      const tilt = new Q().slerp(new Q().setFromUnitVectors(S.up, level), near);
      S.fwd.applyQuaternion(tilt);
      S.look.premultiply(tilt);
      S.up.copy(level);
    }

    S.fwd.applyAxisAngle(S.up, -turn * dt * 1.25);
    const lean = Math.asin(clamp(S.fwd.dot(S.up), -1, 1)),
      tip = clamp(lean + nose * dt, -1.4, 1.4) - lean;
    S.fwd.applyAxisAngle(new V3().crossVectors(S.up, S.fwd).normalize(), -tip).normalize();
    const open = smooth(0.08, 0.5, alt / this.span),
      far = lerp(7800, Math.max(7800, alt * 0.55), open);
    const cap = clamp(alt * 0.85, 55, far) * (isBoosted ? 2.6 : 1) * this.opt.shipSpeed;
    let want = gas * cap,
      rate = 1.6;
    if (S.lift > 0) {
      S.lift -= dt;
      S.rel.addScaledVector(up, dt * (6 + (3.2 - S.lift) * 26));
      want = Math.max(want, S.lift < 1.6 ? 40 : 0);
    }

    if (S.auto) {
      const A = S.auto,
        q = A.i === undefined ? null : this.worldAt(A.i);
      A.t += dt;
      const here = S.rel.clone().add(this.planetPos(p)),
        goal = q
          ? this.planetPos(q).clone()
          : this.voyage
              .bearing(A)
              .multiplyScalar(this.voyage.span * 3)
              .add(here);
      if (q) {
        const side = here.clone().sub(goal).normalize(),
          stop = q.radius * (q.isStar ? 2.1 : 2.6),
          sunward = goal.clone().negate().normalize();
        goal.addScaledVector(side.addScaledVector(sunward, 0.8).normalize(), stop);
      }

      const to = goal.clone().sub(here),
        d = to.length();
      const dir = to.clone().normalize();
      const sunGap = here.clone().addScaledVector(dir, Math.max(0, -here.dot(dir)));
      if (
        !q?.isStar &&
        sunGap.length() < this.sun.size * 1.8 &&
        here.dot(dir) < 0 &&
        d > this.sun.size
      ) {
        dir
          .addScaledVector(sunGap.lengthSq() > 1 ? sunGap.normalize() : new V3(0, 1, 0), 0.9)
          .normalize();
      }

      for (const o of P) {
        if (o.lost || (o === q && d < q.radius)) {
          continue;
        }

        const c = this.planetPos(o).sub(here),
          t = c.dot(dir);
        if (t > 0 && t < d) {
          const miss = dir.clone().multiplyScalar(t).sub(c),
            m = miss.length();
          if (m < o.radius * 1.5) {
            dir
              .addScaledVector(
                m > 1 ? miss.normalize() : new V3(0, 1, 0),
                0.8 * (1 - m / (o.radius * 1.5)) + 0.15,
              )
              .normalize();
          }
        }
      }

      S.fwd.lerp(dir, clamp(dt * (1.2 + A.t * 0.5))).normalize();
      if (Math.abs(S.fwd.dot(S.up)) > 0.9) {
        S.up.addScaledVector(S.fwd, -S.fwd.dot(S.up)).normalize();
      }

      const line = new V3(0, 0, 1).applyQuaternion(S.quat).dot(dir);
      want =
        Math.min(
          d * 0.85,
          (q
            ? Math.max(11000, alt * 0.8 * open)
            : clamp(alt * 1.4, 14000, this.voyage.span * 0.35)) * this.opt.shipSpeed,
        ) * smooth(0.3, 0.97, line);
      rate = 1.3 + (want < S.speed ? 3 : 0);
      if (q && d < q.radius * 0.5 && A.t > 1) {
        S.auto = null;
        S.face = { i: A.i, t: 2.2 };
        this.onArrive?.(A.i);
      }
    }

    S.speed += (want - S.speed) * clamp(dt * rate);
    if (S.auto || turn || nose) {
      S.face = null;
    }

    if (S.face && (S.face.t -= dt) > 0) {
      S.fwd
        .lerp(
          this.planetPos(this.worldAt(S.face.i)).sub(this.planetPos(p)).sub(S.rel).normalize(),
          clamp(dt * 2.2),
        )
        .normalize();
      if (Math.abs(S.fwd.dot(S.up)) > 0.9) {
        S.up.addScaledVector(S.fwd, -S.fwd.dot(S.up)).normalize();
      }
    }

    const sway = clamp(
      (new V3().crossVectors(was, S.fwd).dot(S.up) / Math.max(dt, 0.004)) * 0.45,
      -0.9,
      0.9,
    );
    S.roll += (sway - S.roll) * clamp(dt * 3.5);
    S.quat.slerp(this.sailAim(), clamp(dt * 3.4));
    const f = new V3(0, 0, 1).applyQuaternion(S.quat);
    S.rel.addScaledVector(f, S.speed * dt);
    const n = S.rel.clone().applyQuaternion(inv).normalize(),
      low = Math.max(v.height(n.x, n.y, n.z), v.seaR || 0) + 9;
    if (S.rel.length() < low) {
      S.rel.setLength(lerp(S.rel.length(), low, clamp(dt * 9)));
      if (S.rel.length() < low - 6) {
        S.rel.setLength(low - 6);
      }
    }

    const sunAt = this.planetPos(p).add(S.rel),
      hot = (this.sun?.size || 7000) * 1.35;
    if (sunAt.length() < hot) {
      S.rel.add(sunAt.clone().setLength(hot).sub(sunAt));
    }

    S.want = clamp(S.want, 17, 420);
    S.dist *= Math.pow(S.want / S.dist, clamp(dt * 5));
    this.shipView.follow({ look: L, aim: this.sailAim(), isSteering: !!(turn || nose), dt });
    const rush = clamp(S.speed / 6000),
      back = new V3(0, 0.17, -1).applyQuaternion(S.look).normalize(),
      away = S.dist * (1 + rush * 0.35),
      cam = S.rel.clone().addScaledVector(back, away),
      side = S.rel.clone().addScaledVector(new V3(0, -0.02, 0).applyQuaternion(S.look), away);
    const cn = cam.clone().applyQuaternion(inv).normalize(),
      cl = Math.max(v.height(cn.x, cn.y, cn.z), v.seaR || 0) + 2.5;
    if (cam.length() < cl) {
      cam.setLength(cl);
    }

    let quat = new Q().setFromRotationMatrix(
      new THREE.Matrix4().lookAt(
        cam,
        side.addScaledVector(new V3(0, 0, 1).applyQuaternion(S.look), away * 0.5),
        new V3(0, 1, 0).applyQuaternion(S.look),
      ),
    );

    if (this.blend) {
      const B = this.blend;
      B.t += dt / 2.6;
      const m = smooth(0, 1, B.t);
      cam.copy(B.pos.clone().lerp(cam, m));
      quat = B.quat.clone().slerp(quat, m);
      if (B.t >= 1) {
        this.blend = null;
      }
    }

    this.camWorld = cam.clone().add(this.planetPos(p));
    this.camQuat = quat;
    this.pos.copy(cam).applyQuaternion(inv);
    this.quat.copy(inv).multiply(quat);
    this.alt = alt;
    this.rush = rush;
    this.ship.put(
      S.rel.clone().applyQuaternion(inv),
      inv
        .clone()
        .multiply(S.quat)
        .multiply(new Q().setFromAxisAngle(new V3(0, 0, 1), -S.roll)),
    );
    this.ship.update(dt, {
      power:
        S.auto || gas > 0 ? 0.55 + 0.45 * Math.max(rush, Number(isBoosted)) : 0.12 + 0.3 * rush,
      hover: S.lift > 0 ? clamp(S.lift) : 0,
      gear: S.lift > 1.2 ? 1 : 0,
      warp: smooth(0.5, 1, rush),
    });
  }

  setHour(h) {
    const p = this.planets[this.focus];
    if (!p) {
      return;
    }

    const q = this.planetRot(p).invert(),
      s = this.planetPos(p).negate().applyQuaternion(q),
      at =
        this.mode === 'orbit'
          ? this.camWorld.clone().sub(this.planetPos(p)).applyQuaternion(q)
          : this.me;
    const here = Math.atan2(at.x, at.z),
      noon = Math.atan2(s.x, s.z);
    this.spinAdd = this.spinAdd || {};
    this.spinAdd[p.i] = (this.spinAdd[p.i] || 0) + (noon - here) + ((h - 12) / 24) * 6.28319;
  }

  hour() {
    const p = this.planets?.[this.focus];
    if (!p || !this.sunLocal) {
      return 12;
    }

    const at = this.mode === 'ground' ? this.me : this.pos,
      h = Math.atan2(at.x, at.z) - Math.atan2(this.sunLocal.x, this.sunLocal.z);

    return ((((h / 6.28319) * 24 + 12) % 24) + 24) % 24;
  }

  sky() {
    if (!this.planets || this.focus < 0) {
      return null;
    }

    return this.now;
  }

  place() {
    const p = this.planets?.[this.focus];
    if (!p || this.mode !== 'ground') {
      return null;
    }

    const u = this.me.clone().normalize(),
      v = this.views[this.focus],
      h = v.groundAt(u.x, u.y, u.z).airy;

    const cave = this.inCave ? this.caves.caveAt(this.me.toArray()) : null;

    return {
      biome: cave
        ? caveName(cave.plan.theme)
        : biomeName(
            p,
            latTemp(p, u.y) - p.lapse * Math.max(0, h - Math.max(p.sea, -0.6)),
            this.now.moist ?? 0,
            h - (p.sea > -5 ? p.sea : 0),
          ),
      isCave: !!cave,
      height: this.me.length() - Math.max(v.seaR || 0, p.sea > -5 ? 0 : p.radius) - 1.7,
      lat: Math.asin(u.y) * 57.3,
    };
  }

  tune(dt) {
    if (!this.opt.auto || document.hidden) {
      return;
    }

    const change = this.pace.watch(dt, this.mode, this.opt);
    if (!change) {
      return;
    }

    Object.assign(this.opt, change);
    if (change.quality) {
      this.resize();
    }
  }

  frame(dt) {
    dt = Math.min(dt, 0.1);
    this.time += dt;
    this.clock += dt * (this.mode === 'ground' ? this.opt.daySpeed : 0.6);
    this.light.uTime.value = this.time;
    this.moveCamera(dt);
    this.lean = leanCloser(this.lean, this.leanWanted, dt);
    leanCamera(this.cam, this.lean, this.size);
    this.cam.zoom = this.lens;
    this.dome.work(dt);
    this.voyage.enrich(dt);
    this.updateShipVisibility();
    if (this.mode === 'map' || this.mode === 'warp' || this.mode === 'deep') {
      this.drawMap(dt);
      return;
    }

    const cam = this.cam,
      P = this.planets;
    cam.fov = this.opt.fov + (this.mode === 'ship' ? 20 * (this.rush || 0) : 0);
    cam.quaternion.copy(this.quat);
    const r = this.renderer;
    this.warmUp();

    const p = this.focus >= 0 && P ? P[this.focus] : null,
      v = p && this.views[this.focus];
    const anchor = p ? this.planetPos(p) : new V3(),
      rot = p ? this.planetRot(p) : new Q(),
      inv = rot.clone().invert();
    const sunLocal = (this.sunLocal = anchor.clone().negate().applyQuaternion(inv));
    let day = 0;
    if (p) {
      const u = this.pos.clone().normalize(),
        high = this.pos.length() / p.radius;
      day =
        smooth(-0.12, 0.2, u.dot(sunLocal.clone().normalize())) *
        smooth(1.12, 1.0, high) *
        clamp(p.press * 2.2);
    }

    this.dayness = day;
    this.lowness = p ? smooth(1.16, 1.03, this.pos.length() / p.radius) : 0;

    const isHere = P && this.T > 925;
    if (isHere) {
      const reveal = smooth(925, 985, this.T),
        sunC = starColor(this.sun.temp);
      this.star.group.position.copy(sunLocal);
      this.star.update(this.sun, this.time, reveal);
      this.star.group.scale.setScalar(Math.max(0.02, reveal));
      const dim = p && this.mode !== 'orbit' ? 1 : 1;
      this.star.halo.scale.setScalar(this.sun.size * 9 * dim);
      this.disk.visible = this.T < 1130;
      this.disk.position.copy(sunLocal);
      this.disk.quaternion.copy(inv);
      const du = this.disk.userData.u;
      du.uA.value = smooth(925, 985, this.T) * (1 - smooth(1010, 1130, this.T));
      du.uTime.value = this.time;
      du.uScale.value = this.pixels;
      du.uC.value.copy(sunC).multiply(new V3(1, 0.62, 0.36));
      const thin =
        0.2 * smooth(2.3, 1.2, this.camWorld ? this.camWorld.length() / (this.span || 1) : 0);
      this.lines.visible =
        thin > 0.004 &&
        this.opt.orbits &&
        (this.mode === 'orbit' || (this.mode === 'ship' && this.lowness < 0.2)) &&
        this.T > 1040;
      this.lines.position.copy(sunLocal);
      this.lines.quaternion.copy(inv);
      this.lines.children.forEach((l, i) => {
        l.visible = !P[i].lost;
        // a line is one point wide at any size, so a big picture makes up for it with light
        l.material.opacity = Math.min(1, (this.mode === 'ship' ? thin : 0.2) * GRAIN.value);
      });
      for (const l of this.lines.children) {
        if (l.userData.host >= 0) {
          l.position.copy(this.planetPos(P[l.userData.host]));
        }
      }

      this.star.move(this.time, inv, this.quat);
      this.belts.visible = this.T > 1040;
      this.belts.position.copy(sunLocal);
      this.belts.quaternion.copy(inv);
      for (const b of this.belts.children) {
        b.material.uniforms.uScale.value = this.pixels;
        b.material.uniforms.uC.value.copy(sunC).multiplyScalar(1.6);
      }

      const M = new THREE.Matrix4(),
        F = new THREE.Frustum();
      this.patches.nextFrame();
      this.views.forEach((w, i) => {
        const q = P[i],
          wp = this.planetPos(q),
          wr = this.planetRot(q);
        w.group.visible = !q.lost && this.T >= 985 && wp.length() > this.sun.size * 0.98;
        w.group.position.copy(wp).sub(anchor).applyQuaternion(inv);
        w.group.quaternion.copy(inv).multiply(wr);
        if (i === this.focus) {
          w.group.position.set(0, 0, 0);
          w.group.quaternion.identity();
          if (w.group.parent !== this.near) {
            this.near.add(w.group);
          }
        } else if (w.group.parent !== this.far) {
          this.far.add(w.group);
        }

        const local = this.pos
          .clone()
          .sub(w.group.position)
          .applyQuaternion(w.group.quaternion.clone().invert());
        w.air.uCam.value.copy(local);
        w.air.uSun.value.copy(wp).negate().normalize().applyQuaternion(wr.clone().invert());
        const power =
          1.7 *
          Math.pow(clamp(q.flux, 0.05, 8), 0.12) *
          (this.phase === this.starDef.kind ? 1 : 0.16);
        w.air.uSunCol.value
          .copy(sunC)
          .lerp(new V3(1, 1, 1), 0.35)
          .multiplyScalar(
            power *
              1.32 *
              (i === this.focus && this.down
                ? 1 - 0.72 * smooth(0.45, 1, this.now.cloud * this.opt.clouds) * this.lowness
                : 1),
          );
        const here = i === this.focus && this.down ? 1 : 0;
        const fog =
          here * this.lowness * (this.now.fog * 1.5 + this.now.rain * 0.16 + this.now.dust * 1.7);
        w.air.uHaze.value = w.baseHaze + fog;
        w.air.uClear.value = clearness(q, here * this.lowness * murkOf(this.now));
        w.air.uHazeCol.value.copy(w.hazeCol);
        if (here && this.now.dust > 0.2) {
          w.air.uHazeCol.value.lerp(new V3(0.95, 0.6, 0.32), this.now.dust * 0.8);
        }

        if (here && this.now.fog + this.now.rain > 0.2) {
          w.air.uHazeCol.value.lerp(
            new V3(0.8, 0.86, 0.95),
            clamp(this.now.fog + this.now.rain * 0.7),
          );
        }

        if (here) {
          this.murk(w.air);
        }

        const ray = w.u.uRay.value;
        w.light.uSkyCol.value
          .set(ray.x, ray.y, ray.z)
          .multiplyScalar(0.95)
          .add(w.hazeCol.clone().multiplyScalar(w.air.uHaze.value * 0.1))
          .multiply(w.air.uSunCol.value)
          .multiplyScalar(0.55 * (1 + 0.8 * here * this.lowness * smooth(0.45, 1, this.now.cloud)));
        w.u.uClouds.value = this.opt.clouds;
        w.u.uCloud.value.set(this.opt.clouds, 3.1, 1, 0);
        w.clouds.visible = this.opt.clouds > 0.02 && q.cloudy > 0.02 && this.wantClouds !== false;
        if (i === this.focus) {
          w.settleRidges();
          cam.position.copy(this.pos);
          cam.near = 1;
          cam.far = 1e7;
          cam.updateProjectionMatrix();
          cam.updateMatrixWorld();
          F.setFromProjectionMatrix(
            M.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse),
          );
          w.lod(local, F, 1.15 * this.opt.drawFar * Math.max(1, this.lens));
        } else if (w.group.visible) {
          w.lod(local, null, 0.5);
        }
      });
      this.patches.draw(r);
      if (p && shown(v)) {
        this.tendCaves(dt, p, v);
        if (this.flora) {
          this.life3d(dt, p, v, sunLocal);
        }
      }
    }

    // a phone is slow to leave a picture and come back to it, so whatever is drawn elsewhere (the
    // land's shape, the shadows) is done before the picture is begun
    this.post.start({ isSoft: isSoftPicture({ mode: this.mode, time: this.T }) });
    this.drawSpace(inv, day);
    r.clearDepth();
    if (isHere) {
      cam.position.copy(this.pos);
      cam.near = 60;
      cam.far = 4e6;
      cam.updateProjectionMatrix();
      r.render(this.far, cam);
      r.clearDepth();
      if (p && shown(v)) {
        const alt = Math.max(
          1.5,
          this.pos.length() - v.height(...this.pos.clone().normalize().toArray()),
        );

        cam.near = nearPlane({
          height: alt,
          followedDistance: this.followedDistance(),
          isSailing: this.mode === 'ship',
        });
        cam.far = Math.max(9000, this.pos.length() + p.radius * (p.ring ? 4 : 1.6));
        cam.updateProjectionMatrix();
        r.render(this.near, cam);
      } else if (!p && this.mode === 'ship') {
        this.drawShipAlone();
      }
    }

    const forced = {
      clear: 0.03,
      cloudy: 0.62,
      rain: 0.95,
      storm: 1,
      snow: 0.95,
      fog: 0.5,
      dust: 0.1,
    }[this.weather.opt.sky];
    this.light.uCover.value.set(
      forced ?? 0,
      forced === undefined || !p || !this.down ? 0 : this.lowness,
    );
    const f = this.post.final.uniforms;
    f.time.value = this.time;
    f.bloom.value = 0.62 * this.opt.bloom;
    const want =
      this.opt.exposure *
      (p && this.mode !== 'orbit'
        ? lerp(this.mode === 'ship' ? 1.12 : 1.35, 0.92, day) *
          lerp(1, 0.6, day * (1 - clamp(p.water * 8)) * (1 - clamp(p.magma * 3)))
        : 1.0) *
      (this.down ? 1 + 0.22 * shadeOf(this.indoors) : 1);
    f.exposure.value += (want - f.exposure.value) * clamp(dt * 2);
    this.post.run();
  }

  drawSpace(inv, day) {
    if (!(this.T > 0 && this.cosmos)) {
      return;
    }

    const { cam, renderer: r, planets: P } = this;
    this.cosmos.group.quaternion.copy(inv);
    this.dome.mesh.quaternion.copy(this.voyage.turn);
    this.cosmos.stars.quaternion.copy(this.voyage.turn);

    const c = this.cosmicPos();
    cam.position.copy(c.applyQuaternion(inv));
    cam.near = 0.2;
    cam.far = 5000;
    cam.updateProjectionMatrix();

    this.cosmos.veil = this.dawn.isOn ? gasLeft(this.T) : 1;
    this.cosmos.update(
      this.T,
      this.time,
      this.pixels,
      smooth(930, 1000, this.T),
      (1 - day) ** 4 *
        this.voyage.hush *
        (this.mode === 'ground' ? 1 - 0.9 * this.now.cloud * clamp(this.now.cloud * 2) : 1),
    );

    r.render(this.space, cam);
    if (this.dawn.isOn) {
      this.dawn.draw(cam);
    }

    if (P && this.T > 985 && this.camWorld && this.camQuat) {
      this.voyage.backdrop(
        cam,
        (1 - day) ** 4 *
          (this.mode === 'ground' ? 1 - 0.95 * this.now.cloud : 1) *
          smooth(985, 1040, this.T),
      );
    }
  }

  leaveCaves() {
    if (this.caves.view) {
      this.caves.clear();
      this.caves.view = null;
    }
  }

  tendCaves(dt, planet, view) {
    const isNear = this.pos.length() < planet.radius + planet.relief * 3 + CAVES_SEEN;
    const isLow = this.down || this.mode === 'ship';
    if (!isNear || !isLow || !view.ridge.ridges) {
      this.leaveCaves();
      return;
    }

    const { space } = this.caves;
    this.caves.update(view, (this.down ? this.me : this.pos).toArray(), dt);
    if (this.caves.space !== space) {
      this.floraDirty = true;
    }

    this.lightCaves(planet, view);
  }

  lightCaves({ veg }, view) {
    const region = nearest(regions, this.me.clone().normalize().toArray());
    view.u.uLeaf.value.set(...mossTint(veg[region * 3 + 1]));
    view.u.uPixels.value = this.pixels;

    this.caves.shine({ time: this.time, greenness: clamp(veg[region * 3] * 2) });
  }

  // the astronaut stands in the light of the cave, not in that of the land above it
  lightHero(dt, sun) {
    const now = lightOn(this.caves, waistOf(this.me.toArray()), sun.toArray());
    this.indoors = easeLight(this.indoors, now, clamp(dt * 6));

    const { sun: sunny, sky, inner } = bodyLight(this.indoors);
    const { uSunCol, uSkyCol, uInner } = this.heroLight;
    uSunCol.value.copy(this.shared.uSunCol.value).multiplyScalar(sunny);
    uSkyCol.value.copy(this.shared.uSkyCol.value).multiplyScalar(sky);
    uInner.value.set(...inner);
  }

  floorAt(at) {
    const { space } = this.caves;
    const spot = at.toArray();

    return space ? space.floorUnder(waistOf(spot)) : this.views[this.focus].height(...unit(spot));
  }

  get inCave() {
    return this.caves.isInside(waistOf(this.me.toArray()));
  }

  stopAtWalls(before) {
    const { space } = this.caves;
    if (space) {
      const to = waistOf(this.me.toArray());
      const at = stepByWalls(space, { from: waistOf(before.toArray()), to });
      this.me.add(new V3(...at).sub(new V3(...to)));
    }
  }

  followedDistance() {
    const { hero, me, mode, pos, sail, ship } = this;
    const isHeroSeen = hero?.group.parent && hero.body.visible;

    return distanceToFollowed({
      isSailing: mode === 'ship',
      sailDistance: sail.dist,
      heroDistance: isHeroSeen ? pos.distanceTo(me) : null,
      shipDistance: ship.group.visible ? pos.distanceTo(ship.group.position) : null,
    });
  }

  murk(air) {
    const amount = this.post.final.uniforms.under.value;
    if (amount < 0.01) {
      return;
    }

    const thick = (air.uAir.value.y * HAZE_FALL) / SIGHT_UNDER_WATER;
    air.uHaze.value = lerp(air.uHaze.value, thick, amount);
    air.uClear.value *= 1 - amount;
    air.uHazeCol.value.lerp(new V3(...MURK), amount);

    const sea = this.views[this.focus].seaR;
    air.uSunCol.value.multiplyScalar(lerp(1, lightAtDepth(sea - this.pos.length()), amount));
  }

  cosmicPos() {
    const t = this.T,
      d =
        t < 200
          ? lerp(330, 250, t / 200)
          : t < 700
            ? lerp(250, 120, smooth(200, 700, t))
            : t < 820
              ? lerp(120, 62, smooth(700, 820, t))
              : t < 880
                ? lerp(62, 105, smooth(820, 880, t))
                : lerp(105, 0.02, smooth(880, 1000, t));

    return new V3(0, 0, 1).applyQuaternion(this.camQuat || this.quat).multiplyScalar(d);
  }

  life3d(dt, p, v, sunLocal) {
    const up = this.me.clone().normalize(),
      sun = sunLocal.clone().normalize(),
      sunUp = up.dot(sun);
    const e = new V3(up.z, 0, -up.x).normalize(),
      n = up.clone().cross(e).negate();
    if (n.y < 0) {
      n.negate();
    }

    const w = this.now,
      wx = this.weather;
    this.wxTick += dt * 0.55;
    let ticks = 0;
    while (this.wxTick > 1 && ticks++ < 2) {
      this.wxTick -= 1;
      wx.step(1);
      this.wxPaint = true;
    }

    if (this.wxPaint && (this.paintIn = (this.paintIn || 0) - dt) < 0) {
      v.paint(p, wx);
      this.wxPaint = false;
      this.paintIn = 1.5;
    }

    const g = v.height(up.x, up.y, up.z),
      next = wx.at(
        [up.x, up.y, up.z],
        sunUp,
        ((g - Math.max(v.seaR, p.radius - p.relief)) / p.relief) * 0 +
          Math.max(0, (g - v.seaR) / p.relief) * (v.seaR ? 1 : 0),
      );
    const soft = this.wxFirst === p.i ? clamp(dt * 0.7) : 1;
    this.wxFirst = p.i;
    for (const k in next) {
      w[k] =
        typeof next[k] === 'number' && typeof w[k] === 'number'
          ? lerp(w[k], next[k], soft)
          : next[k];
    }

    this.shared.uWindDir.value.copy(e).multiplyScalar(w.e).addScaledVector(n, w.n).normalize();
    this.shared.uWind.value = clamp(0.15 + w.wind * 0.8, 0, 2) * clamp(p.press * 4, 0.05, 1);
    if (w.storm > 0.45 && Math.random() < dt * 0.35 * w.storm) {
      this.flash = 1;
    }

    this.flash *= Math.exp(-dt * 7);
    this.light.uFlash.value = this.flash * (Math.random() < 0.75 ? 1 : 0.25) * 0.9;
    const sea = v.seaR,
      under = sea && this.pos.length() < sea ? 1 : 0;
    this.post.final.uniforms.under.value = lerp(
      this.post.final.uniforms.under.value,
      under,
      clamp(dt * 8),
    );
    this.under = under;
    const high = this.pos.length() - g;
    this.falling.update(
      dt,
      fallingSeen(this.now, { isUnder: under, height: high, shelter: 1 - this.indoors.sky }),
      this.pos,
      { e, u: up, n },
      this.localMove(e, up, n),
      0.12 + 0.9 * smooth(-0.1, 0.2, sunUp),
    );
    this.lightHero(dt, sun);
    this.light.uLamp.value = lerp(
      this.light.uLamp.value,
      lampPower({
        isOn: this.opt.lamp && this.mode === 'ground',
        sunUp,
        depth: sea ? sea - this.me.length() : 0,
        shade: shadeOf(this.indoors),
      }),
      clamp(dt * 2),
    );
    this.flora.amount = this.opt.plants;
    this.fauna.max = this.opt.animals;
    this.fauna.speed = this.opt.animalSpeed;
    this.flora.far = Math.round(clamp((this.view.dist - 60) / 12, 0, 26) / 6) * 6;
    const alt = this.pos.length() - g;
    const pace = plantPace(alt, this.view.dist);
    if (this.flora.far !== this.farWas || this.flora.hasGrass !== pace.hasGrass) {
      this.farWas = this.flora.far;
      this.flora.hasGrass = pace.hasGrass;
      this.floraDirty = true;
    }

    if (
      up.distanceTo(this.scan) * p.radius > pace.apart ||
      (this.floraDirty && !this.flora.job && this.time - (this.floraAt || 0) > 0.7)
    ) {
      this.scan.copy(up);
      this.flora.request(v, this.life, this.me);
      this.floraDirty = false;
      this.floraAt = this.time;
    }

    this.flora.work(PLANT_BUDGET);
    this.fauna.update(dt, v, this.me, sunUp, this.flora);
    this.fauna.draw(p.g);
    this.flora.group.visible = this.fauna.group.visible = alt < 1500;
    if (this.opt.shadows && sunUp > 0.03 && alt < 420) {
      const c = this.sunCam,
        R = clamp(this.view.dist * 1.25, 46, 330),
        s = this.me
          .clone()
          .addScaledVector(this.forward(), Math.min(30, 12 + this.view.dist * 0.3)),
        up2 = Math.abs(sun.y) > 0.95 ? new V3(1, 0, 0) : Y;
      c.left = c.bottom = -R;
      c.right = c.top = R;
      c.near = 10;
      c.far = 900;
      c.position.copy(s).addScaledVector(sun, 430);
      c.up.copy(up2);
      c.lookAt(s);
      const step = (2 * R) / 2048,
        L = new V3().copy(c.position).applyQuaternion(c.quaternion.clone().invert());
      L.x = Math.round(L.x / step) * step;
      L.y = Math.round(L.y / step) * step;
      c.position.copy(L.applyQuaternion(c.quaternion));
      c.updateProjectionMatrix();
      c.updateMatrixWorld();
      this.light.uShadowMat.value.multiplyMatrices(c.projectionMatrix, c.matrixWorldInverse);
      this.light.uShadowOn.value = -1;
      const hide = [v.group, this.falling.mesh],
        was = hide.map((o) => o.visible);
      hide.forEach((o) => {
        o.visible = false;
      });
      const map = this.light.uShadowMap.value;
      this.light.uShadowMap.value = null;
      this.renderer.setRenderTarget(this.shadow);
      this.renderer.clear();
      this.renderer.render(this.near, c);
      this.light.uShadowMap.value = map;
      hide.forEach((o, i) => {
        o.visible = was[i];
      });
      this.light.uShadowOn.value = 1;
    } else {
      this.light.uShadowOn.value = 0;
    }
  }

  localMove(e, u, n) {
    const m = this.moved;
    const o = { x: m.dot(e), y: m.dot(u), z: m.dot(n) };
    m.set(0, 0, 0);

    return o;
  }

  forward() {
    const u = this.me.clone().normalize();

    return this.ground.heading.clone().addScaledVector(u, -this.ground.heading.dot(u)).normalize();
  }

  moveCamera(dt) {
    const k = this.keys,
      L = this.look;
    if (this.mode === 'warp') {
      L.x = L.y = 0;
      return;
    }

    if (this.mode === 'deep') {
      this.voyage.fly(dt, L);
      L.x = L.y = 0;
      if (this.mode === 'ship') {
        this.sailOn(dt, L);
      }

      return;
    }

    if (this.mode === 'map' && this.T >= 985) {
      this.mapFlight.fly(dt);
      const c = this.chart.camera(dt, L);
      this.pos.copy(c.pos);
      this.quat.copy(c.quat);
      L.x = L.y = 0;
      return;
    }

    if (this.T < 985 && this.mode !== 'cosmic') {
      this.leaveGround();
      this.voyage.unboard();
      this.adrift = false;
      this.ship.group.visible = false;
      this.mode = 'cosmic';
      this.focus = -1;
      this.orbit.dist = this.orbit.wantDist = (this.span || 110000) * 2.1;
    }

    if (this.T >= 985 && this.mode === 'cosmic') {
      this.mode = 'orbit';
      if (!this.travel) {
        this.orbit.dist = this.orbit.wantDist = (this.span || 110000) * 2.1;
      }
    }

    if (this.mode === 'ship') {
      this.sailOn(dt, L);
    } else if (this.mode === 'cosmic' || this.mode === 'orbit') {
      const o = this.orbit;
      o.yaw -= L.x * 0.005;
      o.pitch = clamp(o.pitch + L.y * 0.005, -1.45, 1.45);
      if (this.mode === 'cosmic') {
        o.yaw += dt * 0.03;
      }

      let target = this.targetPos();
      if (this.travel) {
        const t = this.travel;
        t.t = Math.min(1, t.t + dt / 2.2);
        const s = t.t * t.t * (3 - 2 * t.t);
        o.dist =
          Math.exp(lerp(Math.log(t.d0), Math.log(t.d1), s)) *
          (1 +
            Math.sin(Math.PI * s) *
              clamp((target.distanceTo(t.from) / Math.max(t.d0, t.d1)) * 0.4, 0, 3));
        target = t.from.clone().lerp(target, 1 - Math.pow(1 - s, 3));
        if (t.y1 !== undefined) {
          o.yaw = lerp(t.y0, t.y1, s);
          o.pitch = lerp(t.p0, t.p1, s);
        }

        if (t.t >= 1) {
          this.travel = null;
        }
      } else {
        const min =
          this.focus >= 0 ? this.planets[this.focus].radius * 1.42 : (this.sun?.size || 7000) * 1.6;
        o.wantDist = clamp(o.wantDist, min, (this.span || 110000) * 4);
        o.dist *= Math.pow(o.wantDist / o.dist, clamp(dt * 6));
      }

      const dir = new V3(
        Math.cos(o.pitch) * Math.cos(o.yaw),
        Math.sin(o.pitch),
        Math.cos(o.pitch) * Math.sin(o.yaw),
      );
      this.camWorld = target.clone().addScaledVector(dir, o.dist);
      this.camQuat = new Q().setFromRotationMatrix(
        new THREE.Matrix4().lookAt(this.camWorld, target, Y),
      );
      if (this.focus >= 0 && this.planets) {
        const p = this.planets[this.focus],
          inv = this.planetRot(p).invert();
        this.pos.copy(this.camWorld).sub(this.planetPos(p)).applyQuaternion(inv);
        this.quat.copy(inv).multiply(this.camQuat);
      } else {
        this.pos.copy(this.camWorld);
        this.quat.copy(this.camQuat);
      }
    } else if (this.mode === 'flight') {
      const f = this.flight,
        p = this.planets[this.focus],
        v = this.views[this.focus];
      f.t = Math.min(1, f.t + dt / f.dur);
      const s = f.t < 0.5 ? 4 * f.t ** 3 : 1 - (-2 * f.t + 2) ** 3 / 2;
      const u0 = f.a.clone().normalize(),
        u1 = f.b,
        full = new Q().setFromUnitVectors(u0, u1),
        u = u0.clone().applyQuaternion(new Q().slerp(full, smooth(0, 0.8, f.t)));
      const g = Math.max(v.height(u.x, u.y, u.z), v.seaR || 0),
        a0 = f.a.length() - g,
        a1 = f.up ? Math.max(1, f.high - g) : f.end - g;
      const alt = Math.exp(lerp(Math.log(Math.max(1.7, a0)), Math.log(Math.max(1.7, a1)), s));
      this.pos.copy(u).multiplyScalar(g + alt);
      {
        const m = smooth(0, 0.92, f.t),
          e = 1 - (1 - m) ** 3,
          K = this.parked,
          a = f.from.clone().normalize(),
          z = K.at.clone().normalize(),
          w = a.clone().applyQuaternion(new Q().slerp(new Q().setFromUnitVectors(a, z), e)),
          hi = Math.exp(lerp(Math.log(Math.max(2, f.from.length() - K.at.length() + 1)), 0, e)) - 1;
        this.ship.put(
          w.multiplyScalar(K.at.length() + hi),
          f.turn.clone().slerp(K.quat, smooth(0.1, 0.85, f.t)),
        );
        this.ship.update(dt, {
          power: 0.5 * (1 - m),
          hover: f.t > 0.4 && f.t < 0.94 ? 1 : 0,
          gear: f.t > 0.45 ? 1 : 0,
        });
      }

      if (f.t > 0.95) {
        this.hero.body.visible = this.view.dist > 1.3;
      }

      this.hero.pose(
        dt,
        this.foot(),
        this.me.clone().normalize(),
        0,
        null,
        false,
        0,
        this.opt.size,
        this.time,
      );
      const goal = f.up
        ? f.goal
        : new Q().setFromRotationMatrix(
            new THREE.Matrix4().lookAt(
              this.pos,
              new V3(),
              Math.abs(u.y) > 0.97 ? new V3(1, 0, 0) : Y,
            ),
          );
      this.quat.copy(f.q0).slerp(goal, smooth(f.up ? 0.25 : 0, 0.95, f.t));
      this.camQuat = this.planetRot(p).multiply(this.quat);
      if (f.t >= 1) {
        if (f.up) {
          this.mode = 'ground';
          this.ground.vy = 0;
          this.ground.grounded = true;
          this.onLanded?.();
        } else {
          const w = this.pos.clone().applyQuaternion(this.planetRot(p));
          this.orbit.dist = this.orbit.wantDist = w.length();
          this.orbit.yaw = Math.atan2(w.z, w.x);
          this.orbit.pitch = Math.asin(clamp(w.y / w.length(), -1, 1));
          this.leaveGround();
          this.mode = 'orbit';
        }
      }
    } else if (this.mode === 'ground') {
      this.walk(dt, k, L);
    }

    L.x = L.y = 0;
  }

  foot() {
    return this.me.clone().addScaledVector(this.me.clone().normalize(), -1.72);
  }

  heights() {
    const view = this.views[this.focus];

    return heightsOf({
      eyes: this.me.length(),
      floor: this.floorAt(this.me),
      sea: view.seaR,
    });
  }

  slope(dist) {
    return -lerp(0.2, 1.12, smooth(1.6, 6.6, Math.log(Math.max(1, dist))));
  }

  groundQuat() {
    const u = this.me.clone().normalize(),
      f = this.forward(),
      side = new V3().crossVectors(f, u).normalize(),
      d = f.clone().applyAxisAngle(side, this.ground.pitch);

    return new Q().setFromRotationMatrix(new THREE.Matrix4().lookAt(new V3(), d, u));
  }

  chase(dt, still) {
    const p = this.planets[this.focus],
      v = this.views[this.focus],
      V = this.view,
      G = this.ground,
      u = this.me.clone().normalize(),
      f = this.forward(),
      side = new V3().crossVectors(f, u).normalize();
    V.want = clamp(V.want, 0.6, p.radius * 2.1);
    if (!still) {
      V.dist *= Math.pow(V.want / V.dist, clamp(dt * 7));
    }

    if (V.dist < 1.3) {
      return { pos: this.me.clone(), quat: this.groundQuat(), first: true };
    }

    const back = dipDistance(V.dist, G.dip),
      d = f.clone().applyAxisAngle(side, clamp(G.pitch, -1.5, 0.9)),
      aim = this.foot()
        .addScaledVector(u, 1.3 * this.opt.size)
        .multiplyScalar(1 - smooth(500, 2600, V.dist)),
      pos = aim.clone().addScaledVector(d, -back);
    const inside = !still && this.inCave;
    if (inside) {
      return this.chaseInCave(dt, { pos, aim, up: u });
    }

    V.room = null;

    this.clearOfCliffs(dt, pos, still);

    const n = pos.clone().normalize(),
      floor = v.height(n.x, n.y, n.z) + 0.55 + back * 0.02;
    pos.setLength(
      v.seaR
        ? dipHeight(pos.length(), { sea: v.seaR, floor, dip: G.dip })
        : Math.max(pos.length(), floor),
    );

    return {
      pos,
      quat: new Q().setFromRotationMatrix(new THREE.Matrix4().lookAt(pos, aim, u)),
      first: false,
    };
  }

  clearOfCliffs(dt, pos, still) {
    const { view: chase, me: eyes } = this;
    if (still || chase.dist > FAR_VIEW) {
      chase.clear = 1;
      return;
    }

    const land = this.views[this.focus];
    const share = clearShare(eyes.toArray(), pos.toArray(), (at) => land.height(...unit(at)));
    chase.clear = grownTo(share, chase.clear, dt * CLIFF_EASE);
    pos.lerpVectors(eyes, pos, Math.max(NEAREST_VIEW, chase.clear));
  }

  chaseInCave(dt, { pos, aim, up }) {
    const eyes = this.me.clone().addScaledVector(up, -0.25);
    const places = { eyes: eyes.toArray(), wanted: pos.toArray(), aim: aim.toArray() };
    const { at, look, room, isClose } = caveChase(this.caves.space, places, {
      room: this.view.room,
      dt,
    });
    this.view.room = room;

    const place = new V3(...at);
    const turn = new THREE.Matrix4().lookAt(place, new V3(...look), up);

    return { pos: place, quat: new Q().setFromRotationMatrix(turn), first: false, isClose };
  }

  zoom(k) {
    const V = this.view,
      G = this.ground,
      was = V.want;
    if (was < 1.3 && k > 1) {
      V.want = V.dist = 3.2;
      G.pitch = Math.min(G.pitch, -0.2);
    } else {
      V.want = was * k;
    }

    V.want = clamp(V.want, 0.6, (this.planets?.[this.focus]?.radius || 1500) * 2.1);
    if (V.want < 1.8 && k < 1) {
      V.want = 0.6;
      G.pitch = clamp(G.pitch, -0.3, 0.3);
      return;
    }

    G.pitch = clamp(G.pitch + (this.slope(V.want) - this.slope(was)) * 1.05, -1.5, 0.3);
  }

  setView(dist) {
    this.view.want = dist;
    if (dist > 1.3) {
      if (this.view.dist < 1.3) {
        this.view.dist = 2;
      }

      this.ground.pitch = this.slope(dist);
    } else {
      this.ground.pitch = 0;
    }
  }

  hit(px, py) {
    const p = this.planets[this.focus],
      v = this.views[this.focus],
      d = this.ray(px, py),
      at = this.pos.clone();
    if (this.inCave) {
      const far = this.caves.space.reachAlong(at.toArray(), d.toArray(), { most: 160, body: 0.1 });

      return far < 160 ? at.addScaledVector(d, far) : null;
    }

    for (let i = 0; i < 260; i++) {
      const l = at.length(),
        g = Math.max(v.height(at.x / l, at.y / l, at.z / l), v.seaR || 0),
        gap = l - g;
      if (gap < 0.12 + this.view.dist * 0.0015) {
        return at.setLength(g);
      }

      if (l > p.radius * 3.4 && d.dot(at) > 0) {
        return null;
      }

      at.addScaledVector(d, Math.max(0.12, gap * 0.45));
    }

    return null;
  }

  walkTo(px, py) {
    const at = this.hit(px, py);
    if (at) {
      this.ground.goal = at;
      this.hero.spotSize = clamp(this.view.dist / 26, 0.7, 26);
    }

    return !!at;
  }

  walk(dt, k, L) {
    const p = this.planets[this.focus],
      v = this.views[this.focus],
      G = this.ground,
      u = this.me.clone().normalize(),
      seen = this.pos.clone(),
      third = this.view.dist > 1.3;
    G.heading.copy(this.forward()).applyAxisAngle(u, -L.x * (third ? 0.0042 : 0.0026));
    const inside = this.inCave,
      highest = inside ? 0.9 : 0.3;
    G.pitch = clamp(G.pitch - L.y * (third ? 0.0036 : 0.0026), -1.5, third ? highest : 1.5);
    const f = this.forward(),
      side = new V3().crossVectors(f, u).normalize();
    const has = (...c) => (c.some((x) => k.has(x)) ? 1 : 0);
    const mx = has('KeyD') - has('KeyA') + this.stick.x,
      my = has('KeyW') - has('KeyS') - this.stick.y;
    const run = has('ShiftLeft', 'ShiftRight'),
      lift = liftOf(k),
      size = this.opt.size;
    const h0 = this.floorAt(this.me),
      sea = v.seaR,
      under = isUnderWater(this.me.length(), sea),
      swim = sea && h0 < sea - 1.2 && this.me.length() < sea + 1.9 && !G.fly;
    const far =
      third && !inside ? clamp(1 + (Math.min(this.view.dist, this.view.want) - 45) / 75, 1, 16) : 1;
    const speed =
      (G.fly ? 24 + Math.min(260, (this.me.length() - h0) * 0.9) : swim ? 7.5 : 5.2) *
      (run ? 2.3 : 1) *
      this.opt.walk *
      far;
    const aim = f.clone();
    if (G.fly && !third) {
      aim.applyAxisAngle(side, clamp(G.pitch, -1.2, 1.2));
    } else if (swim && (under || (!third && G.pitch < -0.35))) {
      aim.applyAxisAngle(side, swimTilt(G.pitch, third));
    }

    const go = aim.multiplyScalar(my).addScaledVector(side, mx);
    if (go.lengthSq() > 1) {
      go.normalize();
    }

    if (go.lengthSq() > 0.01) {
      G.goal = null;
    } else if (G.goal) {
      const to = G.goal.clone().sub(this.me);
      to.addScaledVector(u, -to.dot(u));
      const l = to.length();
      if (l < 0.7 + speed * dt) {
        G.goal = null;
      } else {
        go.copy(to.multiplyScalar(1 / l));
      }
    }

    G.vel = (G.vel || new V3()).lerp(go.multiplyScalar(speed), clamp(dt * 9));
    const before = this.me.clone();
    this.me.addScaledVector(G.vel, dt);
    this.stopAtWalls(before);
    const d = this.me.clone().normalize(),
      h = this.floorAt(this.me),
      roof = this.caves.space
        ? this.caves.space.roofOver(waistOf(this.me.toArray())) - HEAD_ROOM
        : Infinity;
    let r = this.me.length();
    const eye = 1.72;
    let thrust = 0;
    if (G.fly) {
      thrust = jetThrust(lift);
      const flown = flyStep(
        { radius: r, rise: G.vy },
        {
          ground: h + eye,
          water: sea ? sea + 0.6 : 0,
          ceiling: Math.min(p.radius * 1.5, roof),
          lift,
          boost: (run ? 2.3 : 1) * this.opt.walk,
          dt,
        },
      );
      r = flown.radius;
      G.vy = flown.rise;
      if (flown.touched) {
        Object.assign(G, landedState(flown.touched));
      }
    } else if (swim) {
      const swum = swimStep(
        { radius: r, rise: G.vy },
        { sea, floor: h + 0.9, lift, dt, time: this.time },
      );
      r = swum.radius;
      G.vy = swum.rise;
      G.grounded = false;
    } else {
      const gv = 9.8 * p.g * this.opt.gravity;
      if (G.grounded && has('Space')) {
        G.vy = 6.4;
        G.grounded = false;
        G.hop = 0.35;
      }

      G.hop = Math.max(0, (G.hop || 0) - dt);
      thrust = G.hop > 0 ? 0.8 : 0;
      G.vy -= gv * dt;
      r += G.vy * dt;
      if (r <= h + eye) {
        r = G.grounded || G.vy < -0.5 ? lerp(this.me.length(), h + eye, clamp(dt * 14)) : h + eye;
        if (r < h + eye - 0.25) {
          r = h + eye - 0.25;
        }

        G.vy = 0;
        G.grounded = true;
      } else if (G.grounded && r < h + eye + 0.8 + speed * 0.05) {
        r = lerp(this.me.length(), h + eye, clamp(dt * 14));
        G.vy = 0;
      } else {
        G.grounded = false;
      }
    }

    const headed = underRoof({ radius: r, rise: G.vy }, { roof, ground: h + eye });
    r = headed.radius;
    G.vy = headed.rise;

    if (this.snap) {
      r = Math.max(r, h + eye);
      this.snap = false;
    }

    this.me.copy(d).multiplyScalar(r);
    this.updateWater(dt, { isSwimming: !!swim, sea, up: d });
    const pace = G.vel.length() / far,
      moving = pace > 0.4 ? G.vel.clone().normalize() : null,
      c = this.chase(dt);
    this.pos.copy(c.pos);
    this.quat.copy(c.quat);
    this.moved.add(this.pos).sub(seen);
    if (c.first && G.grounded) {
      this.pos.addScaledVector(d, Math.sin(this.time * 9) * 0.025 * clamp(pace / 6));
    }

    this.hero.body.visible = !c.first && !c.isClose;
    this.hero.swimming(swim ? { climb: moving ? moving.dot(d) : 0, isUnder: G.under } : null);
    this.hero.pose(
      dt,
      this.foot(),
      d,
      pace,
      moving || (c.first ? f : null),
      G.fly || swim || !G.grounded,
      c.first ? 0 : thrust,
      size,
      this.time,
    );
    this.hero.mark(G.goal, d, this.time);
    const b = this.foot()
      .addScaledVector(d, 1.1 * size)
      .addScaledVector(this.hero.face, c.first ? 0 : 0.9);
    this.light.uBody.value.set(b.x, b.y, b.z, c.first ? 0 : 1);
    this.aimTorch(d, side, c.first);
    this.camQuat = this.planetRot(p).multiply(this.quat);
    this.ship.put(this.parked.at, this.parked.quat);
    this.ship.update(dt, { gear: 1 });
  }

  updateWater(dt, { isSwimming, sea, up }) {
    const { ground, me, spray } = this;
    const before = { swim: ground.swim, under: ground.under, dip: ground.dip };
    const after = waterState(before, {
      isSwimming,
      radius: me.length(),
      sea,
      distance: this.view.want,
      dt,
    });
    Object.assign(ground, after);

    const strength = splashStrength(before, after, ground.vy);
    if (strength) {
      spray.splash(up.clone().multiplyScalar(sea), up, strength);
    }

    if (after.under) {
      spray.breathe(me, up, breathEffort(ground.vel.length()), dt);
    }

    spray.update(dt, { up, sea, pixels: this.pixels });
  }

  aimTorch(up, side, isFirst) {
    const ground = this.ground,
      ahead = isFirst ? this.forward() : this.hero.face.clone(),
      across = isFirst ? side : new V3().crossVectors(ahead, up).normalize(),
      toward = ahead.applyAxisAngle(across, torchTilt({ ...ground, isFirst })).normalize();
    this.light.uBeam.value.copy(toward);

    this.torch.shine({
      from: this.foot()
        .addScaledVector(up, (ground.swim ? 1.1 : 1.75) * this.opt.size)
        .add(toward),
      toward,
      power: isFirst ? 0 : this.light.uLamp.value,
      isUnder: ground.under,
    });
  }

  paintSuit() {
    const o = this.opt;
    this.colors.uSuit.value.copy(o.suit < 0.01 ? new V3(...PLAIN_WHITE) : hsl(o.suit, 0.55, 0.72));
    this.colors.uStripe.value.copy(hsl(o.stripe, 0.97, 0.48));
    this.colors.uHull.value.copy(o.hull < 0.01 ? new V3(...HULL_WHITE) : hsl(o.hull, 0.45, 0.72));
    this.colors.uTrim.value.copy(hsl(o.trim, 0.97, 0.48));
  }

  openMap(cfg) {
    this.leftShip = this.mode === 'ship' ? this.shipPlace() : null;
    this.adrift = this.mode === 'deep';
    const { quat } = this.voyage.eye();
    if (this.down) {
      this.leaveGround();
    }

    this.voyage.turnToMap();
    this.mode = 'map';
    this.sail.auto = null;
    this.chart.open(cfg, this.adrift ? this.voyage.placeOnMap() : this.voyage.star);
    this.chart.face(quat);
    this.mapFlight.begin(this.adrift ? this.sail.speed : 0);
    this.voyage.bringShip();
  }

  takeHelm() {
    const { chart, voyage } = this;
    if (!this.adrift) {
      voyage.castOff(this.sail.fwd);
      chart.here = voyage.placeOnMap();
      this.adrift = true;
      this.leftShip = null;
    }

    if (chart.g.key !== voyage.gal.key || chart.level === 'universe') {
      chart.settle(voyage.gal);
    }

    chart.sel = chart.here;
    chart.trace();
    chart.isFollowing = true;
    this.onHelm?.();
  }

  closeMap() {
    if (this.mode !== 'map') {
      return;
    }

    if (this.adrift) {
      this.sail.look.copy(this.lookingAlong(this.chart.heading(new V3())));
      this.shipView.hold();
      this.sail.dist = HANDED_OVER_AT;
      this.sail.want = CHASE;
      this.voyage.board();
      return;
    }

    this.voyage.unboard();
    this.ship.group.visible = false;
    this.mode = 'orbit';
    this.travel = null;
    this.focus = -1;
    this.orbit.wantDist = this.span * 2.1;
    this.orbit.dist = this.orbit.wantDist * 1.7;
  }

  bestWorld() {
    return this.planets.reduce(
      (a, q) => {
        if (q.kind === 'gas' || q.lost) {
          return a;
        }

        const s =
          q.stage * 2 + (q.sea > -5 ? 1 : 0) - Math.abs(Math.log(Math.max(1e-6, q.flux))) * 0.8;

        return s > a.s ? { s, i: q.i } : a;
      },
      {
        s: -99,
        i: Math.max(
          this.planets.length ? 0 : -1,
          this.planets.findIndex((q) => !q.lost),
        ),
      },
    ).i;
  }

  startWarp(hues) {
    this.adrift = false;
    if (hues) {
      this.chart.wu.uA.value.copy(hsl(hues[0], 0.6, 0.86));
      this.chart.wu.uB.value.copy(hsl(hues[1], 0.75, 0.8));
    }

    this.leaveGround();
    this.near.remove(this.ship.group);
    this.chart.warp.add(this.ship.group);
    this.ship.use(null);
    this.ship.group.visible = true;
    this.mode = 'warp';
    this.warpT = 0;
    this.focus = -1;
    this.travel = null;
  }

  endWarp() {
    this.chart.warp.remove(this.ship.group);
    this.near.add(this.ship.group);
    this.mode = 'orbit';
    this.focus = -1;
    this.orbit.dist = this.orbit.wantDist = this.span * 2.1;
    this.orbit.pitch = 0.4;
    const best = this.bestWorld();
    this.board(best);
    const p = this.worldAt(best),
      at = p.isStar
        ? new V3(0, p.radius, p.radius * 4.4)
        : this.planetPos(p)
            .normalize()
            .multiplyScalar(-p.radius * 15)
            .add(new V3(0, p.radius * 4, p.radius * 5));
    this.sail.rel.copy(at);
    this.sail.speed = Math.max(9000, p.isStar ? p.radius : 0);
    this.sail.dist = 34;
    this.course(best);
    this.steer(at.clone().negate());
  }

  drawMap(dt) {
    const r = this.renderer,
      cam = this.cam,
      C = this.chart;
    this.post.start({ isSoft: isSoftPicture({ mode: this.mode, time: this.T }) });
    if (this.mode === 'deep') {
      this.voyage.draw(dt);
    } else if (this.mode === 'warp') {
      this.warpT += dt;
      const k = smooth(0, 1.4, this.warpT);
      C.wu.uGo.value += dt * lerp(12, 210, k);
      C.wu.uLong.value = k;
      cam.position.set(0, 0, 0);
      cam.quaternion.identity();
      cam.fov = this.opt.fov + 26 * k;
      cam.near = 0.1;
      cam.far = 400;
      cam.updateProjectionMatrix();
      const S = this.ship,
        w = Math.sin(this.time * 0.9) * 0.05;
      S.put(
        new V3(
          Math.sin(this.time * 0.7) * 0.5,
          -3.4 + Math.sin(this.time * 1.1) * 0.25,
          -21 - 5 * k,
        ),
        new Q().setFromEuler(new THREE.Euler(0.05, Math.PI, w)),
      );
      S.flat.uCam.value.copy(cam.position);
      S.update(dt, { power: 1, gear: 0, warp: k, planet: false });
      S.own.uBase.value.copy(S.group.position);
      r.render(C.warp, cam);
    } else {
      C.u.uDeep.value = 0;
      C.u.uSkip.value.set(1e6, 0, 0);
      C.gu.uK.value = C.gu.uOwn.value = C.webu.uK.value = 1;
      C.neb.visible = C.cloud.visible = true;
      C.work(12);
      this.dome.mesh.quaternion.identity();
      this.cosmos?.stars.quaternion.identity();
      cam.fov = this.opt.fov;
      cam.quaternion.copy(this.quat);
      C.u.uScale.value = this.pixels;
      C.u.uTime.value = this.time;
      C.u.uNow.value = this.T + (this.shift || 0);
      if (this.cosmos) {
        this.cosmos.group.quaternion.identity();
        cam.position.set(0, 0, 0);
        cam.near = 0.2;
        cam.far = 5000;
        cam.updateProjectionMatrix();
        this.cosmos.veil = 1;
        this.cosmos.update(
          Math.max(1200, this.T),
          this.time,
          this.pixels,
          1,
          C.level === 'universe' ? 0 : 0.24,
        );
        if (this.cosmos.dome) {
          this.cosmos.dome.visible = C.level === 'stars';
        }

        r.render(this.space, cam);
      }

      cam.position.copy(this.pos);
      cam.near = 0.05;
      cam.far = 9000;
      cam.updateProjectionMatrix();
      r.render(C.level === 'universe' ? C.deep : C.scene, cam);
      this.voyage.drawShipOnMap(dt);
    }

    const f = this.post.final.uniforms;
    f.time.value = this.time;
    f.bloom.value = 0.9 * this.opt.bloom;
    f.under.value = 0;
    f.exposure.value = lerp(f.exposure.value, this.opt.exposure, clamp(dt * 4));
    this.post.run();
  }

  project(v, pos = this.pos, quat = this.quat) {
    const c = v.clone().sub(pos).applyQuaternion(quat.clone().invert());
    if (c.z > -0.01) {
      return null;
    }

    const t = Math.tan((this.cam.fov * Math.PI) / 360);

    return {
      x: ((c.x / -c.z / t / this.cam.aspect) * 0.5 + 0.5 - this.lean.x) * this.size.w,
      y: (0.5 - (c.y / -c.z / t) * 0.5 - this.lean.y) * this.size.h,
      d: -c.z,
    };
  }

  ray(px, py) {
    const n = new V3(
      (px / this.size.w + this.lean.x) * 2 - 1,
      1 - (py / this.size.h + this.lean.y) * 2,
      0.5,
    );
    this.cam.updateMatrixWorld();
    this.cam.position.copy(this.pos);
    const t = Math.tan((this.cam.fov * Math.PI) / 360);

    return new V3(n.x * t * this.cam.aspect, n.y * t, -1).normalize().applyQuaternion(this.quat);
  }

  screen(world) {
    const p = this.focus >= 0 && this.planets ? this.planets[this.focus] : null,
      a = p ? this.planetPos(p) : new V3(),
      inv = p ? this.planetRot(p).invert() : new Q();
    const c = world
      .clone()
      .sub(a)
      .applyQuaternion(inv)
      .sub(this.pos)
      .applyQuaternion(this.quat.clone().invert());
    if (c.z > 0) {
      return null;
    }

    const t = Math.tan((this.cam.fov * Math.PI) / 360);

    return {
      x: ((c.x / -c.z / t / this.cam.aspect) * 0.5 + 0.5 - this.lean.x) * this.size.w,
      y: (0.5 - (c.y / -c.z / t) * 0.5 - this.lean.y) * this.size.h,
      d: -c.z,
    };
  }

  portrait(kind, genes, id, size = 220) {
    if (!this.studio) {
      const s = (this.studio = {
        scene: new THREE.Scene(),
        cam: new THREE.PerspectiveCamera(30, 1, 0.05, 100),
        rt: new THREE.WebGLRenderTarget(size, size, { type: THREE.UnsignedByteType, samples: 4 }),
        out: new THREE.WebGLRenderTarget(size, size),
      });
      s.u = {
        uSun: { value: new V3(0.45, 0.72, 0.55).normalize() },
        uSunCol: { value: new V3(2.6, 2.5, 2.3) },
        uRay: { value: new V3() },
        uHazeCol: { value: new V3(1, 1, 1) },
        uAir: { value: new THREE.Vector4(1, 1, 2, 0) },
        uHaze: { value: 0 },
        uCam: { value: new V3() },
        uNight: { value: 0 },
        uClear: { value: 0 },
        ...this.light,
        uShadowOn: { value: 0 },
        uShadowMap: { value: null },
        uBody: { value: new THREE.Vector4(0, 0, 0, 0) },
        uSkyCol: { value: new V3(0.5, 0.55, 0.62) },
        uLamp: { value: 0 },
        uFlash: { value: 0 },
        uTime: { value: 0.6 },
        uWindDir: { value: new V3() },
        uWind: { value: 0 },
      };
      s.tone = new THREE.ShaderMaterial({
        uniforms: { a: { value: null } },
        vertexShader:
          'varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }',
        fragmentShader:
          'uniform sampler2D a; varying vec2 vUv; void main(){ vec4 c=texture2D(a,vUv); vec3 x=c.rgb; gl_FragColor=vec4(pow(x,vec3(1./2.2)),c.a); }',
      });
      s.box = document.createElement('canvas');
      s.box.width = s.box.height = size;
    }

    const s = this.studio,
      animal = kind === 'animal',
      geo = animal ? creatureGeometry(genes, id) : plantGeometry(genes, id);
    if (animal) {
      geo.setAttribute(
        'iAnim',
        new THREE.InstancedBufferAttribute(
          new Float32Array([0.9, 0.35, genes[AG.wings] > 0.55 ? 0.7 : 0, 0]),
          4,
        ),
      );
    }

    const mat = animal ? creatureMaterial(s.u, genes, id) : propMaterial(s.u, { leaf: false }),
      m = new THREE.InstancedMesh(geo, mat, 1),
      lift = 1000;
    m.setMatrixAt(0, new THREE.Matrix4().makeTranslation(0, lift, 0));
    m.frustumCulled = false;
    geo.computeBoundingBox();
    const b = geo.boundingBox,
      c = b.getCenter(new V3()),
      R = b.getSize(new V3()).length() * 0.5;
    c.y += lift;
    s.scene.clear();
    s.scene.add(m);
    s.cam.position.copy(c).add(new V3(0.78, 0.3, 0.62).normalize().multiplyScalar(R * 3.7));
    s.cam.near = R * 0.5;
    s.cam.far = R * 12;
    s.cam.up.set(0, 1, 0);
    s.cam.lookAt(c);
    s.cam.updateProjectionMatrix();
    s.u.uCam.value.copy(s.cam.position);
    const r = this.renderer,
      col = new THREE.Color();
    r.getClearColor(col);
    const alpha = r.getClearAlpha();
    r.setRenderTarget(s.rt);
    r.setClearColor(0, 0);
    r.clear();
    r.render(s.scene, s.cam);
    s.tone.uniforms.a.value = s.rt.texture;
    r.setRenderTarget(s.out);
    r.clear();
    this.post.quad.material = s.tone;
    r.render(this.post.scene, this.post.cam);
    const px = new Uint8Array(size * size * 4);
    r.readRenderTargetPixels(s.out, 0, 0, size, size, px);
    r.setRenderTarget(null);
    r.setClearColor(col, alpha);
    const x = s.box.getContext('2d'),
      im = x.createImageData(size, size);
    for (let y = 0; y < size; y++) {
      im.data.set(px.subarray((size - 1 - y) * size * 4, (size - y) * size * 4), y * size * 4);
    }

    x.putImageData(im, 0, 0);
    geo.dispose();
    mat.dispose();
    m.dispose();

    return s.box.toDataURL();
  }
}
function shown(v) {
  return v && v.group.visible;
}
export { bodyLength };
