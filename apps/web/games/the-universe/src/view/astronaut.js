import * as THREE from '../vendor/three/three.module.min.js';
import { propMaterial } from './flora.js';
import { clamp } from '../sim/core.js';
import { airPose, legRoom, stridePace } from '../motion/stride.js';
import { swimLean } from '../motion/swim.js';
import { EngineGlow } from './sculpt/engine-glow.js';
import { jetFlame } from './sculpt/jet-flame.js';
import { NOZZLES } from './suit/joints.js';
import { suitFragment, suitVertex } from './suit/look.js';
import { suitGeometry } from './suit/suit.js';

const V3 = THREE.Vector3;

export class Astronaut {
  constructor(shared, colors) {
    const solo = (geo, mat) => {
      const m = new THREE.InstancedMesh(geo, mat, 1);
      m.frustumCulled = false;

      return m;
    };
    this.anim = new THREE.InstancedBufferAttribute(new Float32Array(4), 4);
    const geo = suitGeometry();
    geo.setAttribute('iAnim', this.anim);
    this.body = solo(
      geo,
      propMaterial(shared, { uniforms: colors, wrap: '.2', ...suitVertex, ...suitFragment }),
    );
    this.jets = new EngineGlow(NOZZLES, jetFlame());
    this.spot = new THREE.Mesh(
      new THREE.TorusGeometry(0.75, 0.07, 8, 40),
      new THREE.MeshBasicMaterial({
        color: new THREE.Color(2.2, 0.75, 0.35),
        transparent: true,
        opacity: 0.9,
      }),
    );
    this.group = new THREE.Group();
    this.group.add(this.body, this.spot, this.jets.group);
    this.spot.frustumCulled = false;
    this.spot.renderOrder = 41;
    this.spot.visible = false;

    this.face = new V3(1, 0, 0);
    this.phase = 0;
    this.amp = 0;
    this.air = 0;
    this.lean = 0;
    this.stroke = null;
    this.afloat = 0;
  }

  swimming(stroke) {
    this.stroke = stroke;
  }

  basis(up, face) {
    const y = up.clone(),
      z = face.clone().addScaledVector(up, -face.dot(up)).normalize(),
      x = new V3().crossVectors(y, z);

    return new THREE.Matrix4().makeBasis(x, y, z);
  }

  pose(dt, foot, up, speed, aim, flying, thrust, size, time) {
    if (aim) {
      this.face.lerp(aim, clamp(dt * 9));
      this.face.addScaledVector(up, -this.face.dot(up));
      if (this.face.lengthSq() < 1e-4) {
        this.face.copy(aim);
      }

      this.face.normalize();
    }

    const isSwimming = !!this.stroke;
    this.afloat += ((isSwimming ? 1 : 0) - this.afloat) * clamp(dt * 6);

    const step = clamp(speed / 5.2, 0, 1.25) * (flying ? 0 : 1),
      kick = 0.25 + 0.55 * clamp(speed / 7);
    this.amp += ((isSwimming ? kick : step) - this.amp) * clamp(dt * 9);
    this.air += (airPose({ isSwimming, isFlying: flying }) - this.air) * clamp(dt * 6);
    this.phase += dt * stridePace(speed, isSwimming);

    const upright = clamp(speed / 14, 0, 0.5) * (flying ? 1.5 : 0.35);
    this.lean +=
      ((isSwimming ? swimLean(this.stroke, speed) : upright) - this.lean) * clamp(dt * 5);

    const M = this.basis(up, this.face)
      .multiply(new THREE.Matrix4().makeRotationX(this.lean))
      .scale(new V3(size, size, size));
    const chest = up.clone().multiplyScalar(size * this.afloat),
      turned = new V3(0, size * this.afloat, 0).applyMatrix4(
        this.basis(up, this.face).multiply(new THREE.Matrix4().makeRotationX(this.lean)),
      );
    M.setPosition(foot.clone().add(chest).sub(turned));

    this.body.setMatrixAt(0, M);
    this.body.instanceMatrix.needsUpdate = true;
    this.anim.array.set([this.phase, this.amp, this.air, 0]);
    this.anim.needsUpdate = true;

    const q = new THREE.Quaternion()
      .setFromRotationMatrix(this.basis(up, this.face))
      .multiply(new THREE.Quaternion().setFromAxisAngle(new V3(1, 0, 0), this.lean));
    this.jets.group.position.copy(foot);
    this.jets.group.quaternion.copy(q);
    this.jets.group.scale.setScalar(size);
    this.jets.burn(this.body.visible ? thrust * legRoom(this.amp) : 0, { time });
  }

  mark(at, up, time) {
    this.spot.visible = !!at;
    if (at) {
      this.spot.position.copy(at).addScaledVector(up, 0.12);
      this.spot.quaternion.setFromUnitVectors(new V3(0, 0, 1), up);
      this.spot.scale.setScalar(this.spotSize * (1 + 0.12 * Math.sin(time * 6)));
    }
  }

  dispose() {
    this.group.traverse((o) => {
      o.geometry?.dispose();
      o.material?.dispose();
    });
  }
}
