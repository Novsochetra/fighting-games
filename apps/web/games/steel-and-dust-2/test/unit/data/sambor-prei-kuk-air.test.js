import { existsSync, readdirSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { SAMBOR_PREI_KUK as COLORS } from '../../../src/art/painted-themes/sambor-prei-kuk.js';
import { SAMBOR_PREI_KUK } from '../../../src/data/backdrops/sambor-prei-kuk.js';
import { fxPath } from '../../../src/render/scene/ambient/fx-sprite.js';
import { drawVultures } from '../../../src/render/scene/ambient/vultures.js';
import { pictureRecorder, picturesOf } from '../../support/picture-recorder.js';

const ART = fileURLToPath(new URL('../../../assets/backdrops/', import.meta.url));
const ownFx = SAMBOR_PREI_KUK.fx.filter((name) => !name.includes('/'));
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
  ...(effect.frames ?? []).flat(),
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
      expect(existsSync(`${ART}${fxPath('sambor-prei-kuk', name)}`), name).toBe(true);
    }
  });

  it('ship no picture of light that nothing loads', () => {
    const files = readdirSync(`${ART}sambor-prei-kuk/fx`).filter((file) => file.endsWith('.png'));

    expect(files.map((file) => file.slice(0, -4)).sort()).toEqual([...ownFx].sort());
  });

  it('draw no bird, bat or butterfly out of boxes: each is cut from a painting', () => {
    const flying = scenes
      .flatMap(([, scene]) => airOf(scene))
      .filter(({ kind }) => ['birds', 'bats', 'butterflies', 'vultures'].includes(kind));

    expect(flying.length).toBeGreaterThan(5);
    expect(flying.every(({ frames }) => frames?.length > 0)).toBe(true);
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
    const { painter, drawn } = pictureRecorder();
    const sprites = picturesOf(Object.fromEntries(kites.frames.map((name) => [name, [11, 17]])));

    for (const cameraX of [4607, 4760, 4900]) {
      drawVultures(painter, { effect: kites, tick: 300, cameraX, colors: COLORS.ambient, sprites });
    }

    expect(drawn).toHaveLength(kites.count * 3);
    expect(drawn.every(({ x, y }) => Number.isFinite(x) && Number.isFinite(y))).toBe(true);
  });
});
