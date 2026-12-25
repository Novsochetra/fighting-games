import { describe, expect, it } from 'vitest';
import { HOLES } from '../../src/land/cave/hole-shader.js';
import { cutHoles, holeUniforms } from '../../src/land/cave/holes.js';
import { MOST_CAVES, MOST_MOUTH_TUBES } from '../../src/land/cave/cave-shape.js';
import { RIDGE } from '../../src/land/ridge/ridge-shader.js';
import { CELLS, WARP } from '../../src/land/ridge/shape.js';
import { linkTexture, writeLinks } from '../../src/land/ridge/ridge-textures.js';
import { ridgeWorld } from '../support/ridge-world.js';

const tube = (id) => ({
  from: [id, 0, 0],
  way: [1, 0, 0],
  up: [0, 1, 0],
  wide: 3,
  wideEnd: 4,
  floor: 0.5,
});
const plan = (count, noise = 7) => ({
  noise,
  middle: [0, 0, 0],
  reach: 50,
  surface: Array.from({ length: count }, (_, i) => tube(i)),
});

describe('the shaders that cut and lift the land', () => {
  it('have every number filled in', () => {
    [HOLES, RIDGE].forEach((shader) => {
      expect(shader).not.toMatch(/undefined|NaN|\[object/);
      expect(shader.split('{')).toHaveLength(shader.split('}').length);
    });
  });

  it('share the shape of the ridges with the ground the player stands on', () => {
    expect(RIDGE).toContain(`${WARP.width}.`);
    expect(RIDGE).toContain(`*${CELLS}+`);
  });
});

describe('the holes in the land', () => {
  it('tell each cave which tunnels are its own', () => {
    const uniforms = holeUniforms();
    cutHoles(uniforms, [plan(3), plan(2)]);
    expect([...uniforms.uTubeEnds.value]).toEqual([3, 5, 5]);
    expect(uniforms.uCaveNoise.value).toBe(7);
  });

  it('are closed again when the caves are gone', () => {
    const uniforms = holeUniforms();
    cutHoles(uniforms, [plan(3)]);
    cutHoles(uniforms, []);
    expect([...uniforms.uTubeEnds.value]).toEqual(Array(MOST_CAVES).fill(0));
  });

  it('never ask for more tunnels than the shader has room for', () => {
    const uniforms = holeUniforms();
    cutHoles(uniforms, [plan(30), plan(30), plan(30)]);
    expect(Math.max(...uniforms.uTubeEnds.value)).toBe(MOST_MOUTH_TUBES);
  });
});

describe('the ridges sent to the shader', () => {
  it('carry the heights of every crest', () => {
    const { ridges } = ridgeWorld();
    const texture = linkTexture(ridges.network);
    writeLinks(texture, ridges);
    const [first] = ridges.crests;
    first.tops.forEach((top, i) => expect(texture.image.data[8 + i]).toBeCloseTo(top, 5));
    expect(texture.image.data[12]).toBeCloseTo(first.life, 5);
  });
});
