import * as THREE from '../vendor/three/three.module.min.js';
import { clamp, lerp, smooth } from '../sim/core.js';
import { isAlone } from '../sim/star-fate.js';
import { galaxyByKey, starsAround, starState, skyOf, skyAt } from '../sim/galaxy.js';
import { REACH, SHIP } from './chart.js';
import { isOutInSpace } from './out-in-space.js';
import { helmOf } from '../motion/helm.js';

const V3 = THREE.Vector3,
  Q = THREE.Quaternion,
  Y = new V3(0, 1, 0),
  EDGE = 0.65,
  GATE = 0.55,
  LEAVING = 1.5,
  SHIP_REACH = 7,
  SEEN_FROM = 110,
  BESIDE_THE_STAR = 0.17;
export const galaxyUnit = (galaxy) => galaxy.R / (0.6 + galaxy.R / 175);

function facingOf(g, time) {
  const n = new V3(...g.n).normalize(),
    x = new V3().crossVectors(n, new V3(0.3, 0.2, 0.93)).normalize(),
    y = new V3().crossVectors(n, x),
    a = (g.seed % 6.28) + time * 0.01 * Math.sign(g.twist);
  const ex = x.clone().multiplyScalar(Math.cos(a)).addScaledVector(y, Math.sin(a)),
    ez = x.multiplyScalar(-Math.sin(a)).addScaledVector(y, Math.cos(a));

  return new Q().setFromRotationMatrix(new THREE.Matrix4().makeBasis(ex, n.negate(), ez));
}

export class Voyage {
  constructor(game, dome) {
    this.game = game;
    this.dome = dome;
    this.at = new V3();
    this.turn = new Q();
    this.rot = new Q();
    this.roam = 1;
    this.rush = 0;
    this.rich = 0;
    this.scene = new THREE.Scene();
    this.since = 9;
    this.painted = '';
    this.su = {
      uGo: { value: 0 },
      uLong: { value: 0 },
      uK: { value: 0 },
      uA: { value: new V3(0.6, 0.75, 1) },
      uB: { value: new V3(1, 0.7, 0.5) },
    };
    const lines = game.chart.lines,
      mat = lines.material.clone();
    mat.uniforms = this.su;
    this.streaks = new THREE.LineSegments(lines.geometry.clone(), mat);
    this.streaks.geometry.setDrawRange(0, 760);
    this.streaks.frustumCulled = false;
    this.scene.add(this.streaks);
  }

  get now() {
    return this.game.T + (this.game.shift || 0);
  }

  get span() {
    return Math.max((this.game.span || 110000) * 2.6, 300000);
  }

  get metres() {
    return this.span / EDGE;
  }

  get ready() {
    return !!this.game.planets && this.game.bornFor === this.star.seed;
  }

  get inShip() {
    return this.deep || this.game.mode === 'ship';
  }

  get deep() {
    return this.game.mode === 'deep';
  }

  get isOut() {
    return isOutInSpace(this.game);
  }

  isIn({ key }) {
    return key === this.gal.key && !(this.isOut && this.ratio > LEAVING);
  }

  load(cfg, star) {
    this.cfg = cfg;
    this.star = star;
    this.sky = skyOf(cfg, star);
    this.turn.setFromUnitVectors(Y, new V3(...this.sky.lean));
    if (
      !this.gal ||
      (!this.isOut && (this.gal.key !== star.g || this.gal.seed !== galaxyByKey(cfg, star.g).seed))
    ) {
      this.gal = galaxyByKey(cfg, star.g);
      this.rot = facingOf(this.gal, this.game.time);
    }

    if (!this.isOut) {
      this.dome.paint(this.sky, true);
      this.painted = star.id;
      this.sync();
    }
  }

  sync() {
    const C = this.game.chart;
    if (C.cfg !== this.cfg || C.g?.key !== this.gal.key) {
      C.cfg = this.cfg;
      C.g = C.gsel = this.gal;
      C.key = '';
      C.sel = null;
    }

    C.here = this.star;
    C.level = 'stars';
    C.u.uNow.value = this.now;
    C.goal.copy(this.deep ? this.at : this.star);
    C.reach = this.inShip ? SHIP_REACH : REACH;
    C.refill();
  }

  eye() {
    if (this.deep) {
      return { pos: this.at, quat: this.game.quat };
    }

    const g = this.game,
      back = this.turn.clone().invert();

    return {
      pos: g.camWorld
        .clone()
        .multiplyScalar(1 / this.metres)
        .applyQuaternion(back)
        .add(this.star),
      quat: back.multiply(g.camQuat),
    };
  }

  farAt(at = this.at) {
    return at
      .clone()
      .multiplyScalar(1 / galaxyUnit(this.gal))
      .applyQuaternion(this.rot)
      .add(this.game.chart.gpos(this.gal));
  }

  see(q) {
    const e = this.eye();

    return this.game.project(new V3(q.x, q.y, q.z), e.pos, e.quat);
  }

  seeGalaxy(q) {
    const e = this.eye();

    return this.game.project(
      this.game.chart.gpos(q),
      this.farAt(e.pos),
      this.rot.clone().multiply(e.quat),
    );
  }

  away(q) {
    return this.awayFrom(this.here, q);
  }

  awayFrom(from, star) {
    return Math.hypot(star.x - from.x, star.y - from.y, star.z - from.z);
  }

  get here() {
    return this.isOut ? this.at : this.star;
  }

  farAway(q) {
    return this.game.chart.gpos(q).distanceTo(this.farAt(new V3().copy(this.here))) * 130;
  }

  around() {
    const now = this.now,
      own = !this.isOut && this.star.id,
      moment = `${this.game.time}|${this.game.mode}|${this.star.id}|${this.game.chart.key}`;
    if (moment !== this.sorted?.moment) {
      this.sorted = { moment, stars: this.sortStars(now, own) };
    }

    return this.sorted.stars;
  }

  sortStars(now, own) {
    return this.game.chart.stars
      .filter((q) => q.id !== own && starState(q, now) !== 'unborn')
      .map((q) => ({ q, d: this.away(q) }))
      .sort((a, b) => a.d - b.d);
  }

  spinShip(q) {
    const S = this.game.sail;
    S.fwd.applyQuaternion(q);
    S.up.applyQuaternion(q);
    S.quat.premultiply(q);
    S.look.premultiply(q);
  }

  leave(world) {
    const g = this.game,
      S = g.sail,
      back = this.turn.clone().invert(),
      L = this.metres;
    this.at
      .copy(world)
      .multiplyScalar(1 / L)
      .applyQuaternion(back)
      .add(this.star);
    this.spinShip(back);
    S.speed /= L;
    S.face = null;
    S.lift = 0;
    g.blend = null;
    if (S.auto && S.auto.i !== undefined) {
      S.auto = null;
    }

    this.roam = EDGE;
    this.board();
    g.onLeave?.();
  }

  board() {
    const g = this.game;
    g.mode = 'deep';
    g.focus = -1;
    g.travel = null;
    this.bringShip();
    g.shipFor = null;
    g.alt = null;
  }

  bringShip() {
    const { near, ship } = this.game;
    near.remove(ship.group);
    this.scene.add(ship.group);
    ship.use(null);
    ship.group.visible = true;
  }

  // out of the pull of the star it was at, the ship is a place of its own on the map
  castOff(ahead) {
    this.at.copy(this.star).addScaledVector(ahead, EDGE);
    this.roam = EDGE;
    this.since = 0;
  }

  // the stars lie in a flat disk, so a level nose keeps the ship among them
  turnToMap() {
    if (this.deep) {
      return;
    }

    const ahead = new V3(0, 0, -1).applyQuaternion(this.eye().quat);
    this.game.steer(ahead.setY(0));
  }

  placeOnMap() {
    const { x, y, z } = this.at;

    return { ...this.star, id: SHIP, name: 'Your ship', g: this.gal.key, x, y, z };
  }

  drift(way) {
    const { chart } = this.game;
    const isBetweenGalaxies = chart.level === 'universe';
    if (isBetweenGalaxies) {
      way.multiplyScalar(galaxyUnit(this.gal));
    }

    this.at.add(way);
    this.ratio = this.at.length() / this.gal.R;
    const next = isBetweenGalaxies && this.nearestGalaxy();
    if (next) {
      this.hop(next);
    }

    Object.assign(chart.here, { g: this.gal.key, x: this.at.x, y: this.at.y, z: this.at.z });
    if (next) {
      chart.settle(next);
    }

    if (!isBetweenGalaxies && this.ratio > LEAVING) {
      chart.leaveGalaxy();
    }
  }

  nearestGalaxy(bound) {
    const { chart } = this.game;
    const far = this.farAt();
    const others = chart.galaxies.filter(
      ({ born, key }) =>
        key !== this.gal.key && born <= this.now && (this.ratio > LEAVING || key === bound?.key),
    );

    let best = null;
    let closest = this.ratio * 0.92;
    for (const galaxy of others) {
      const distance = chart.gpos(galaxy).distanceTo(far) / (0.6 + galaxy.R / 175);
      if (distance < closest) {
        closest = distance;
        best = galaxy;
      }
    }

    return best;
  }

  unboard() {
    const g = this.game;
    this.scene.remove(g.ship.group);
    g.near.add(g.ship.group);
  }

  enter() {
    const g = this.game,
      S = g.sail,
      L = this.metres,
      world = this.at.clone().sub(this.star).multiplyScalar(L).applyQuaternion(this.turn),
      P = g.planets,
      auto = !!S.auto;
    g.T = Math.max(1001, g.T);
    this.spinShip(this.turn);
    this.unboard();
    g.mode = 'ship';
    S.speed *= L;
    S.auto = S.face = null;
    g.blend = null;
    g.shipFor = null;
    let best = -1,
      bd = Infinity;
    P.forEach((q, i) => {
      const d = world.distanceTo(g.planetPos(q));
      if (!q.lost && d < bd) {
        bd = d;
        best = i;
      }
    });
    g.focus = P.length ? Math.max(0, best) : -1;
    S.rel.copy(world).sub(g.planetPos(g.worldAt(g.focus)));
    if (auto) {
      g.course(g.bestWorld());
    }

    g.onEnter?.();
  }

  hop(to) {
    const S = this.game.sail,
      far = this.farAt(),
      was = this.rot.clone(),
      k = galaxyUnit(to) / galaxyUnit(this.gal);
    this.rot = facingOf(to, this.game.time);
    const back = this.rot.clone().invert();
    this.at
      .copy(far)
      .sub(this.game.chart.gpos(to))
      .multiplyScalar(galaxyUnit(to))
      .applyQuaternion(back);
    this.spinShip(back.multiply(was));
    this.gal = to;
    S.speed *= k;
    this.roam *= k;
    this.game.onGalaxy?.(to);
  }

  bearing(A) {
    const to = A.star
      ? new V3(A.star.x, A.star.y, A.star.z).sub(this.star)
      : this.game.chart
          .gpos(A.gal)
          .sub(this.farAt(new V3().copy(this.star)))
          .applyQuaternion(this.rot.clone().invert());

    return to.normalize().applyQuaternion(this.turn);
  }

  landing(g) {
    const r = g.type === 2 ? 0.3 : g.type === 3 ? 0.68 : 0.5,
      a =
        g.type === 1 ? Math.sign(g.twist) * 2.6 * Math.log(r / 0.36) : g.twist * Math.log(r + 0.12),
      p = { x: Math.cos(a) * r * g.R, y: 0, z: Math.sin(a) * r * g.R },
      now = this.now;
    const all = starsAround(this.cfg, g, p, now)
      .map((q) => ({
        q,
        s:
          ({ new: 0, alive: 4, forming: 30, dead: 40 }[starState(q, now)] ?? 999) +
          (isAlone(q) ? 20 : 0) +
          Math.hypot(q.x - p.x, q.y - p.y, q.z - p.z),
      }))
      .sort((a, b) => a.s - b.s);

    return all[0]?.s < 900 ? all[0].q : null;
  }

  fly(dt, look) {
    const g = this.game,
      S = g.sail,
      C = g.chart;
    this.sync();
    this.since += dt;
    const { turn, nose, gas, isBoosted } = helmOf(g);
    if (turn || nose || gas) {
      S.auto = null;
    }

    const was = S.fwd.clone();
    S.fwd.applyAxisAngle(S.up, -turn * dt * 1.25);
    const side = new V3().crossVectors(S.up, S.fwd).normalize(),
      tip = -nose * dt;
    S.fwd.applyAxisAngle(side, tip).normalize();
    S.up.applyAxisAngle(side, tip).addScaledVector(S.fwd, -S.up.dot(S.fwd)).normalize();
    const near = this.around(),
      first = near[0],
      R = this.gal.R,
      slab = Math.hypot(
        Math.max(0, Math.hypot(this.at.x, this.at.z) - R),
        Math.max(0, Math.abs(this.at.y) - R * (this.gal.type === 2 ? 0.6 : 0.08)),
      ),
      room = first && first.d < 28 ? first.d : Math.max(20, slab);
    this.roam *= Math.pow(room / this.roam, clamp(dt * 2.4));
    const cap = clamp(this.roam * 0.95, 0.3, 420) * g.opt.shipSpeed;
    let want = gas * cap * (isBoosted ? 2.6 : 1),
      rate = 1.7;
    if (S.auto) {
      const A = S.auto;
      A.t = (A.t || 0) + dt;
      let to = null,
        slow = 0.85,
        top = Math.max(9, cap * 1.6) * g.opt.shipSpeed;
      if (A.gal && A.gal.key === this.gal.key) {
        const q = this.landing(this.gal);
        if (q) {
          S.auto = { star: q, t: A.t };
        } else {
          S.auto = null;
        }
      }

      if (S.auto?.gal) {
        to = C.gpos(A.gal)
          .sub(this.farAt())
          .multiplyScalar(galaxyUnit(this.gal))
          .applyQuaternion(this.rot.clone().invert());
        slow = 0.55;
        top = Math.max(16, cap * 2.4);
      } else if (S.auto?.star) {
        const q = S.auto.star;
        to = new V3(q.x, q.y, q.z).sub(this.at);
      }

      if (to) {
        const d = to.length(),
          dir = to.multiplyScalar(1 / d);
        S.fwd.lerp(dir, clamp(dt * (1.3 + A.t * 0.4))).normalize();
        if (Math.abs(S.fwd.dot(S.up)) > 0.2) {
          S.up.addScaledVector(S.fwd, -S.fwd.dot(S.up)).normalize();
        }

        want =
          Math.min(d * slow, top) *
          smooth(0.3, 0.97, new V3(0, 0, 1).applyQuaternion(S.quat).dot(dir));
        rate = 1.4 + (want < S.speed ? 3 : 0);
      }
    }

    S.speed += (want - S.speed) * clamp(dt * rate);
    S.quat.slerp(g.sailAim(), clamp(dt * 3.4));
    this.at.addScaledVector(new V3(0, 0, 1).applyQuaternion(S.quat), S.speed * dt);
    const mine = this.star.g === this.gal.key,
      home = mine ? this.away(this.star) : 1e9,
      aim = S.auto?.star,
      cand =
        aim ||
        (first &&
        first.q.id !== this.star.id &&
        first.d < 2.4 &&
        (first.d < 1 ||
          S.fwd.dot(new V3(first.q.x, first.q.y, first.q.z).sub(this.at).normalize()) > 0.4)
          ? first.q
          : null);
    if (cand && cand.id !== this.star.id && this.since > 0.9 && (!aim || home > EDGE)) {
      this.since = 0;
      g.onApproach?.(cand);
    }

    if (first && first.d < GATE) {
      if (this.ready && first.q.id === this.star.id) {
        this.enter();
        return;
      }

      const out = this.at.clone().sub(first.q);
      this.at.add(
        out
          .clone()
          .setLength(GATE + 0.004)
          .sub(out),
      );
    }

    this.loose = mine ? smooth(0.6, 1.9, home) : 1;
    this.ratio = this.at.length() / R;
    const bound = S.auto?.gal;
    const next = (this.ratio > LEAVING || bound) && this.nearestGalaxy(bound);
    if (next) {
      this.hop(next);
    }

    const cell =
      mine && home < 1.8
        ? this.star.id
        : `${this.gal.key}:${[this.at.x, this.at.y, this.at.z].map((v) => Math.round(v / (this.ratio > 1.6 ? 200 : 12)))}`;
    if (cell !== this.painted && this.dome.idle) {
      this.painted = cell;
      this.dome.paint(mine && home < 1.8 ? this.sky : skyAt(this.cfg, this.gal, this.at));
    }

    g.shipView.follow({ look, aim: g.sailAim(), isSteering: !!(turn || nose), dt });
    this.pose(dt, was, S, gas, Number(isBoosted));
  }

  pose(dt, was, S, gas, boost) {
    const g = this.game,
      rush = (this.rush = lerp(this.rush, smooth(0.5, 9, Math.abs(S.speed)), clamp(dt * 3))),
      sway = clamp(
        (new V3().crossVectors(was, S.fwd).dot(S.up) / Math.max(dt, 0.004)) * 0.45,
        -0.9,
        0.9,
      );
    S.roll += (sway - S.roll) * clamp(dt * 3.5);
    S.want = clamp(S.want, 17, 420);
    S.dist *= Math.pow(S.want / S.dist, clamp(dt * 5));
    const away = S.dist * (1 + rush * 0.3),
      up = new V3(0, 1, 0).applyQuaternion(S.look);
    this.cam = new V3(0, 0.17, -1).applyQuaternion(S.look).normalize().multiplyScalar(away);
    g.quat.setFromRotationMatrix(
      new THREE.Matrix4().lookAt(
        this.cam,
        new V3(0, -0.02, 0.5).applyQuaternion(S.look).multiplyScalar(away),
        up,
      ),
    );
    g.camQuat = g.quat.clone();
    g.pos.copy(this.at);
    g.rush = rush;
    g.lowness = 0;
    g.dayness = 0;
    g.ship.put(
      new V3(),
      S.quat.clone().multiply(new Q().setFromAxisAngle(new V3(0, 0, 1), -S.roll)),
    );
    g.ship.update(dt, {
      power: S.auto || gas > 0 ? 0.6 + 0.4 * Math.max(rush, boost) : 0.12 + 0.3 * rush,
      hover: 0,
      gear: 0,
      warp: rush,
      planet: false,
    });
    this.su.uGo.value += dt * lerp(4, 190, rush);
    this.su.uLong.value = rush * 0.8;
    this.su.uK.value = smooth(0.12, 0.8, rush) * 0.32;
    this.streaks.visible = rush > 0.12;
  }

  // the far sky steps back for the near stars, as it does on the star map
  get hush() {
    return lerp(1, 0.5, this.rich);
  }

  // from the ship the near stars look as they do on the star map, to invite a flight to them
  enrich(dt) {
    this.rich = lerp(this.rich, this.inShip ? 1 : 0, clamp(dt * 1.5));
    this.game.chart.u.uRich.value = this.rich;
  }

  backdrop(cam, dim) {
    if (dim < 0.01) {
      return;
    }

    const g = this.game,
      C = g.chart,
      e = this.eye();
    this.sync();
    C.work(4);
    C.u.uDeep.value = 1;
    C.u.uSkip.value.copy(this.star);
    C.u.uK.value = dim;
    C.u.uScale.value = g.pixels;
    C.u.uTime.value = g.time;
    C.neb.visible = this.rich > 0.02;
    C.nu.uK.value = 0.9 * dim * this.rich;
    C.cloud.visible = C.path.visible = false;
    cam.position.copy(e.pos);
    cam.quaternion.copy(e.quat);
    cam.near = 0.01;
    cam.far = 9000;
    cam.updateProjectionMatrix();
    g.renderer.render(C.scene, cam);
    cam.quaternion.copy(g.quat);
  }

  draw(dt) {
    const g = this.game,
      r = g.renderer,
      cam = g.cam,
      C = g.chart,
      w = this.loose ?? 1,
      inside = smooth(1.7, 0.95, this.ratio || 0);
    C.work(6);
    C.grow();
    this.built = lerp(
      this.built || 0,
      C.built === this.gal.key ? 1 : 0,
      clamp(dt * (C.built === this.gal.key ? 1.5 : 30)),
    );
    cam.fov = g.opt.fov + 20 * this.rush;
    cam.quaternion.copy(g.quat);
    C.u.uScale.value = g.pixels;
    C.u.uTime.value = g.time;
    C.u.uNow.value = this.now;
    if (g.cosmos) {
      g.cosmos.group.quaternion.identity();
      g.cosmos.stars.quaternion.identity();
      this.dome.mesh.quaternion.identity();
      this.dome.mesh.visible = true;
      cam.position.set(0, 0, 0);
      cam.near = 0.2;
      cam.far = 5000;
      cam.updateProjectionMatrix();
      const m = g.cosmos.u.uMany;
      m.value = lerp(m.value, this.dome.stars, clamp(dt));
      g.cosmos.update(1200, g.time, g.pixels, 1, lerp(1, lerp(0.5, 0.85, inside), w) * this.hush);
      r.render(g.space, cam);
    }

    const own = smooth(2.4, 5, this.ratio || 0);
    C.gu.uOwn.value = Math.max(own, 1 - this.built) * (1 - inside);
    C.gu.uK.value = lerp(1, 0.16, inside) * w;
    C.webu.uK.value = (1 - inside) * 0.8;
    if (C.gu.uK.value > 0.01) {
      const far = this.farAt();
      C.far.goal.copy(far);
      C.fill();
      cam.position.copy(far);
      cam.quaternion.copy(this.rot).multiply(g.quat);
      cam.near = 0.01;
      cam.far = 400;
      cam.updateProjectionMatrix();
      r.render(C.deep, cam);
      cam.quaternion.copy(g.quat);
    }

    C.u.uDeep.value = 1;
    C.u.uSkip.value.set(1e6, 0, 0);
    C.u.uK.value = 1;
    C.nu.uK.value = Math.max(0.62 * w, 0.9 * this.rich);
    C.cu.uK.value = lerp(0.95, 0.3, inside) * this.built * (1 - own) * Math.max(w, 1 - inside);
    C.neb.visible = C.cloud.visible = true;
    C.path.visible = false;
    cam.position.copy(this.at);
    cam.near = 0.01;
    cam.far = 9000;
    cam.updateProjectionMatrix();
    r.render(C.scene, cam);
    this.lightShip(dt, this.cam);
    this.streaks.position.copy(this.cam);
    this.streaks.quaternion.copy(g.quat);
    r.clearDepth();
    cam.position.copy(this.cam);
    cam.near = clamp(g.sail.dist * 0.05, 0.3, 8);
    cam.far = 2000;
    cam.updateProjectionMatrix();
    r.render(this.scene, cam);
  }

  lightShip(dt, eye) {
    const { ship } = this.game,
      first =
        this.star.g === this.gal.key
          ? new V3().copy(this.star).sub(this.at)
          : this.at.clone().negate();
    ship.flat.uSun.value.lerp(first.normalize(), clamp(dt * 2)).normalize();
    ship.flat.uCam.value.copy(eye);
    ship.own.uBase.value.set(0, 0, 0);
  }

  get placeInView() {
    const { chart, adrift } = this.game;
    if (chart.level === 'universe') {
      return adrift ? this.farAt() : chart.gpos(this.gal);
    }

    return chart.g.key === this.gal.key ? new V3().copy(chart.here) : null;
  }

  // the ship is far too small to see from here, so it is drawn at one size however far off it is
  drawShipOnMap(dt) {
    const { cam, chart, quat, pos, renderer, ship } = this.game;
    const place = this.placeInView?.sub(pos);
    if (!place || place.clone().applyQuaternion(quat.clone().invert()).z > 0) {
      return;
    }

    const below = new V3(0, -1, 0).applyQuaternion(quat);
    if (!chart.isShipOut && chart.level !== 'galaxy') {
      place.addScaledVector(below, place.length() * BESIDE_THE_STAR);
    }

    this.steerOnMap(dt);

    const eye = place.normalize().multiplyScalar(-SEEN_FROM);
    this.lightShip(dt, eye);
    ship.put(new V3(), this.shipTurn);

    cam.position.copy(eye);
    cam.near = 1;
    cam.far = 2000;
    cam.updateProjectionMatrix();

    this.streaks.visible = false;
    renderer.clearDepth();
    renderer.render(this.scene, cam);
  }

  // the map of the universe is turned as space is, and that of a galaxy as the galaxy is
  get shipTurn() {
    const { chart, sail } = this.game;

    return chart.level === 'universe' ? this.rot.clone().multiply(sail.quat) : sail.quat;
  }

  steerOnMap(dt) {
    const { mapFlight, sail, ship } = this.game;
    sail.quat.slerp(this.game.sailAim(), clamp(dt * 3.4));
    const pace = Math.abs(mapFlight.pace);
    ship.update(dt, { power: 0.15 + clamp(pace), gear: 0, warp: clamp(pace), planet: false });
  }
}
