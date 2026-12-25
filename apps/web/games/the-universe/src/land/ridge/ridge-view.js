import { heightAt } from '../../sim/terrain.js';
import { NO_RIDGE, ridgeAt } from './lift.js';
import { cellTexture, linkTexture, writeLinks } from './ridge-textures.js';
import { makeRidges, settleRidges } from './ridges.js';

const shapeKey = ({ shape, sea, magma, relief }) =>
  [shape.drift, shape.uplift, shape.rough, sea, magma, shape.impacts.length]
    .map((value) => value.toFixed(3))
    .concat(relief)
    .join();

export class RidgeView {
  constructor() {
    this.uniforms = {
      uRidgeCells: { value: null },
      uRidgeLinks: { value: null },
      uRidge: { value: 0 },
      uRidgeSize: { value: 1 },
    };
    this.ridges = null;
    this.key = '';
  }

  settle(planet, crust) {
    const key = shapeKey(planet);
    if (key === this.key) {
      return false;
    }

    this.key = key;
    if (!this.ridges) {
      this.make(crust.seed, planet.radius);
    }

    settleRidges(this.ridges, planet, (at) => heightAt(crust, at[0], at[1], at[2]));
    writeLinks(this.uniforms.uRidgeLinks.value, this.ridges);

    return true;
  }

  make(seed, radius) {
    this.ridges = makeRidges(seed, radius);
    this.uniforms.uRidgeCells.value = cellTexture(this.ridges.cells);
    this.uniforms.uRidgeLinks.value = linkTexture(this.ridges.network);
    this.uniforms.uRidge.value = this.ridges.network.links.length ? 1 : 0;
    this.uniforms.uRidgeSize.value = radius;
  }

  at(x, y, deep, base) {
    return this.ridges ? ridgeAt(this.ridges, [x, y, deep], base) : NO_RIDGE;
  }

  dispose() {
    this.uniforms.uRidgeCells.value?.dispose();
    this.uniforms.uRidgeLinks.value?.dispose();
  }
}
