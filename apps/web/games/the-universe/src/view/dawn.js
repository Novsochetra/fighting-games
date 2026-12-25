import { Quaternion, Vector3 } from '../vendor/three/three.module.min.js';
import { lerp, smooth } from '../sim/core.js';
import { allGalaxiesLight, distanceAt, isDawn, ownGalaxyLight } from './dawn-timeline.js';
import { galaxyUnit } from './voyage.js';

const WORK_MS = 8;

// The first billion years as seen from outside: the galaxies here are the ones the map shows later.
export class Dawn {
  constructor(game) {
    this.game = game;
  }

  get isOn() {
    const { T: time, shift } = this.game;

    return !shift && isDawn(time);
  }

  draw(cam) {
    const { chart, T: time } = this.game;
    chart.u.uNow.value = time;
    chart.u.uTime.value = this.game.time;
    chart.u.uScale.value = this.game.pixels;
    chart.work(WORK_MS);

    const state = chart.grow();

    this.drawAllGalaxies(cam, allGalaxiesLight(time), distanceAt(time));
    this.drawOwnGalaxy(cam, ownGalaxyLight(time) * chart.glow(state), distanceAt(time));
    cam.quaternion.copy(this.game.quat);
  }

  drawAllGalaxies(cam, light, distance) {
    const { chart, quat, renderer, T: time } = this.game;
    chart.far.goal.copy(chart.gpos(chart.g));
    chart.fill();

    if (light < 0.004) {
      return;
    }

    chart.gu.uK.value = light;
    chart.gu.uOwn.value = light * smooth(620, 560, time);
    chart.webu.uK.value = light * lerp(0.7, 0.22, smooth(390, 560, time));

    cam.quaternion.copy(quat);
    cam.position.set(0, 0, 1).applyQuaternion(quat).multiplyScalar(distance).add(chart.far.goal);

    this.setClipping(cam, 0.01, 400);
    renderer.render(chart.deep, cam);
  }

  drawOwnGalaxy(cam, light, distance) {
    if (light < 0.004) {
      return;
    }

    const { chart, quat, renderer, voyage, T: time } = this.game;
    const { points, path, neb, cloud } = chart;

    points.visible = false;
    path.visible = false;
    cloud.visible = true;
    neb.visible = time > 700;

    chart.cu.uK.value = light;
    chart.nu.uK.value = light * smooth(700, 750, time);

    const { x, y, z } = voyage.star;

    cam.quaternion.copy(new Quaternion().copy(voyage.rot).invert().multiply(quat));
    cam.position
      .set(0, 0, distance * galaxyUnit(chart.g))
      .applyQuaternion(cam.quaternion)
      .add(new Vector3(x, y, z).multiplyScalar(smooth(690, 760, time)));

    this.setClipping(cam, 0.05, 9000);
    renderer.render(chart.scene, cam);

    points.visible = true;
  }

  setClipping(cam, near, far) {
    Object.assign(cam, { near, far });
    cam.updateProjectionMatrix();
  }
}
