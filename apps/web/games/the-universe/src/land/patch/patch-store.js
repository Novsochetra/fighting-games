import * as THREE from '../../vendor/three/three.module.min.js';
import { SHAPE_FRAG, SHAPE_VERT } from './patch-shader.js';
import { patchKey, SHEET, SLOTS } from './patch-shape.js';
import { Slots } from './slots.js';

const MOST_NEW = 512;
const NO_ROOM = -1;

function sheet() {
  const target = new THREE.WebGLRenderTarget(SHEET, SHEET, {
    format: THREE.RGBAIntegerFormat,
    type: THREE.UnsignedIntType,
    internalFormat: 'RGBA32UI',
    minFilter: THREE.NearestFilter,
    magFilter: THREE.NearestFilter,
    depthBuffer: false,
  });

  return target;
}

function stamps() {
  const geometry = new THREE.InstancedBufferGeometry();
  geometry.setAttribute(
    'position',
    new THREE.Float32BufferAttribute([0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 1, 0], 3),
  );
  for (const [name, size] of [
    ['aPatch', 4],
    ['aDetail', 1],
    ['aSlot', 1],
  ]) {
    geometry.setAttribute(
      name,
      new THREE.InstancedBufferAttribute(new Float32Array(MOST_NEW * size), size),
    );
  }

  return geometry;
}

export const shapeMaterial = (uniforms) =>
  new THREE.ShaderMaterial({
    uniforms,
    glslVersion: THREE.GLSL3,
    vertexShader: SHAPE_VERT,
    fragmentShader: SHAPE_FRAG,
    depthTest: false,
    depthWrite: false,
    blending: THREE.NoBlending,
  });

// The shape of the land takes most of a frame to work out, so each patch is worked out once, on the
// graphics chip, and kept here for as long as the land stands still.
export class PatchStore {
  constructor() {
    this.target = sheet();
    this.slots = new Slots(SLOTS);
    this.lands = 0;
    this.asked = [];
    this.scene = new THREE.Scene();
    this.quads = new THREE.Mesh(stamps());
    this.quads.frustumCulled = false;
    this.scene.add(this.quads);
    this.camera = new THREE.Camera();
  }

  get texture() {
    return this.target.texture;
  }

  newLand() {
    return ++this.lands;
  }

  nextFrame() {
    this.slots.nextFrame();
  }

  forget() {
    this.slots.forget();
  }

  place({ land, material, patches, details }, slots) {
    const fresh = [];
    patches.forEach((patch, i) => {
      const held = this.slots.take(patchKey(land, patch));
      slots[i] = held?.slot ?? NO_ROOM;
      if (held?.isNew) {
        fresh.push({ patch, detail: details[i], slot: held.slot });
      }
    });

    if (fresh.length) {
      this.asked.push({ material, fresh });
    }
  }

  draw(renderer) {
    if (!this.asked.length) {
      return;
    }

    renderer.setRenderTarget(this.target);
    for (const { material, fresh } of this.asked) {
      this.fill(fresh);
      this.quads.material = material;
      renderer.render(this.scene, this.camera);
    }

    this.asked = [];
  }

  fill(fresh) {
    const { aPatch, aDetail, aSlot } = this.quads.geometry.attributes;
    fresh.forEach(({ patch, detail, slot }, i) => {
      aPatch.array.set(patch, i * 4);
      aDetail.array[i] = detail;
      aSlot.array[i] = slot;
    });
    aPatch.needsUpdate = aDetail.needsUpdate = aSlot.needsUpdate = true;
    this.quads.geometry.instanceCount = fresh.length;
  }

  compile(renderer, material) {
    this.quads.material = material;

    return renderer.compileAsync(this.scene, this.camera);
  }
}
