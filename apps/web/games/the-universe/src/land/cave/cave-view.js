import * as THREE from '../../vendor/three/three.module.min.js';
import { setLight } from './baked-light.js';
import { Beam } from './beam.js';
import { MOST_OPENINGS } from './cave-shape.js';
import { decorMesh } from './decor-mesh.js';
import { motesOf } from './motes.js';
import { gridOf } from './grid.js';
import { poolMaterial } from './pool-material.js';
import { rayThrough } from './rays.js';
import { rockMaterial } from './rock-material.js';

const BEAM_POWER = { sky: 0.06, mouth: 0, arch: 0 };

function rockMesh({ skin, light }, uniforms) {
  const shape = new THREE.BufferGeometry();
  shape.setAttribute('position', new THREE.BufferAttribute(skin.places, 3));
  shape.setAttribute('normal', new THREE.BufferAttribute(skin.normals, 3));
  shape.setAttribute('aDepth', new THREE.BufferAttribute(skin.depths, 1));
  shape.setAttribute('aFrost', new THREE.BufferAttribute(skin.frosts, 1));
  shape.setIndex(new THREE.BufferAttribute(skin.faces, 1));
  setLight(shape, light, { prefix: 'a', Attribute: THREE.BufferAttribute });

  return new THREE.Mesh(shape, rockMaterial(uniforms));
}

function openingUniforms({ openings }) {
  const list = Array.from({ length: MOST_OPENINGS }, (_, i) => openings[i]);

  return {
    uOpening: {
      value: list.map((hole) => new THREE.Vector4(...(hole?.at ?? [0, 0, 0]), hole?.wide ?? 0)),
    },
    uShaft: { value: list.map(() => new THREE.Vector4(0, 1, 0, 0)) },
    uOpeningOut: { value: list.map((hole) => new THREE.Vector3(...(hole?.out ?? [0, 1, 0]))) },
  };
}

const isKind = (theme, kind) => (theme.kind === kind ? 1 : 0);

export class CaveView {
  constructor(cave, shared) {
    const { plan, colors } = cave;
    this.plan = plan;
    this.lit = cave.lit;
    this.grid = gridOf(plan);
    this.uniforms = {
      ...shared,
      ...openingUniforms(plan),
      uStone: { value: new THREE.Vector3(...colors.stone) },
      uGlowA: { value: new THREE.Vector3(...colors.lamps[0]) },
      uGlowB: { value: new THREE.Vector3(...colors.lamps[1]) },
      uPool: { value: new THREE.Vector3(...colors.pool) },
      uKind: {
        value: new THREE.Vector4(
          0,
          isKind(plan.theme, 'ice'),
          isKind(plan.theme, 'lava'),
          isKind(plan.theme, 'crystal') + 0.6 * isKind(plan.theme, 'glow'),
        ),
      },
    };

    this.group = new THREE.Group();
    this.group.add(rockMesh(cave, this.uniforms));
    for (const [kind, decor] of Object.entries(cave.decor)) {
      this.group.add(decorMesh(kind, decor, { uniforms: this.uniforms, colors }));
    }

    this.addPool();
    this.group.add(
      motesOf(cave, this.grid, { uniforms: this.uniforms, isBig: plan.theme.kind === 'glow' }),
    );

    this.beams = plan.openings
      .map((opening, id) => ({ opening, id, power: BEAM_POWER[opening.kind] }))
      .filter(({ power }) => power)
      .map(({ opening, id, power }) => ({ beam: new Beam(opening, this.uniforms), id, power }));
    this.group.add(...this.beams.map(({ beam }) => beam.mesh));

    this.group.traverse((part) => {
      part.frustumCulled = false;
    });
  }

  addPool() {
    const { pool, theme } = this.plan;
    if (!pool) {
      return;
    }

    const seen = new THREE.Vector4(1, 1, 1, 1);
    const water = new THREE.Mesh(
      new THREE.CircleGeometry(pool.wide, 48),
      poolMaterial({
        ...this.uniforms,
        uWide: { value: pool.wide },
        uMolten: { value: isKind(theme, 'lava') },
        uPoolSeen: { value: seen },
        uPoolSeenB: { value: seen },
      }),
    );
    water.position.set(...pool.at);
    water.quaternion.setFromUnitVectors(new THREE.Vector3(0, 0, 1), new THREE.Vector3(...pool.up));
    water.renderOrder = 22;
    this.group.add(water);
  }

  update({ sun, color, greenness }) {
    this.uniforms.uKind.value.x = greenness;
    const rays = this.uniforms.uShaft.value;
    this.plan.openings.forEach((opening, i) => {
      const { way, power } = rayThrough(opening, sun);
      rays[i].set(...way, power);
    });
    this.beams.forEach(({ beam, id, power }) => beam.shine({ ray: rays[id], color, power }));
  }

  dispose() {
    this.group.removeFromParent();
    this.group.traverse(({ geometry, material }) => {
      geometry?.dispose();
      material?.dispose();
    });
  }
}
