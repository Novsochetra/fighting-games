import { existsSync, readdirSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { SAMBOR_PREI_KUK as COLORS } from '../../../src/art/painted-themes/sambor-prei-kuk.js';
import { SAMBOR_PREI_KUK } from '../../../src/data/backdrops/sambor-prei-kuk.js';
import { drawVultures } from '../../../src/render/scene/ambient/vultures.js';

const FX = fileURLToPath(new URL('../../../assets/backdrops/sambor-prei-kuk/fx/', import.meta.url));
const scenes = Object.entries(SAMBOR_PREI_KUK.scenes);

const airOf = (scene) => [
  ...(scene.ambient ?? []),
  ...(scene.phaseTwo ?? []),
  ...(scene.afterBoss ?? []),
];

const picturesIn = (effect) => [
  ...(effect.lights ?? []).map((light) => light.name),
  ...(effect.trails ?? []).flatMap((trail) => trail.frames ?? [trail.sprite]),
  ...(effect.sprite ? [effect.sprite] : []),
];

const gradesOf = ({ grade = {}, daybreak }) =>
  [grade, grade.phaseTwo, daybreak?.grade]
    .filter(Boolean)
    .flatMap(({ multiply, lift, sun }) => [multiply, lift, sun])
    .filter(Boolean)
    .map(([name]) => name);

describe("the light and air of Sambor Prei Kuk's zones", () => {
  it('have every picture they lay on listed and on disk', () => {
    for (const [zone, scene] of scenes) {
      for (const name of airOf(scene).flatMap(picturesIn)) {
        expect(SAMBOR_PREI_KUK.fx, `${zone}: ${name}`).toContain(name);
      }
    }

    for (const name of SAMBOR_PREI_KUK.fx) {
      expect(existsSync(`${FX}${name}.png`), name).toBe(true);
    }
  });

  it('ship no picture of light that nothing loads', () => {
    const files = readdirSync(FX).filter((file) => file.endsWith('.png'));

    expect(files.map((file) => file.slice(0, -4)).sort()).toEqual([...SAMBOR_PREI_KUK.fx].sort());
  });

  it('name only colours their theme has, as one it lacks is never drawn', () => {
    for (const [zone, scene] of scenes) {
      for (const { color } of airOf(scene).filter((effect) => effect.color)) {
        expect(COLORS.ambient, zone).toHaveProperty(color);
      }

      for (const name of gradesOf(scene)) {
        expect(COLORS.grade, zone).toHaveProperty(name);
      }
    }
  });

  // a flock without its `turn` is laid nowhere at all, and nothing says so
  it('has its kites in the sky over the ravine, every one of them', () => {
    const kites = SAMBOR_PREI_KUK.scenes.ravine.ambient.find(({ kind }) => kind === 'vultures');
    const drawn = [];
    const painter = { use: () => painter, rect: (x, y) => drawn.push([x, y]) };

    for (const cameraX of [4607, 4760, 4900]) {
      drawVultures(painter, { effect: kites, tick: 300, cameraX, colors: { vulture: 'kite' } });
    }

    expect(drawn.length).toBeGreaterThanOrEqual(kites.count * 3 * 3);
    expect(drawn.flat().every(Number.isFinite)).toBe(true);
  });
});
