import { caveColors } from '../../art/cave-colors.js';
import { smooth } from '../../sim/core.js';
import { heightAt } from '../../sim/terrain.js';
import { ridgeAt } from '../ridge/lift.js';
import { RIDGE_WEATHER } from '../ridge/shape.js';
import { roadsFrom } from '../ridge/roads.js';
import { along, size, unit } from '../vectors.js';
import { CHANNELS, TOWARD } from './light-channels.js';
import { lightCave } from './light-grid.js';
import { lightAt } from './light-at.js';
import { planCave } from './plan.js';
import { powerOf, scatterDecor } from './scatter.js';
import { makeSite } from './site.js';
import { skinWithDepth } from './skin-shape.js';

const NEAR_THE_TOP = 5;
const OFF_THE_WALL = 2.4;
const NO_SEA = -1e4;

function frostOver(planet, aim, { base, lift }) {
  const { T, grad, lapse, sea, water } = planet;
  const above = base + lift * RIDGE_WEATHER - Math.max(sea, -0.6);
  const warmth = T + grad * (1 / 3 - aim[1] * aim[1]) - lapse * Math.max(0, above);

  return water > 0.02 ? smooth(271.5, 266, warmth) : 0;
}

export function landOf({ crust, ridges, planet }) {
  const ridge = (aim) => {
    const base = heightAt(crust, aim[0], aim[1], aim[2]);

    return { base, ...ridgeAt(ridges, aim, base) };
  };

  return {
    pathAt: (aim) => ridge(aim).path,
    frostAt: (aim) => frostOver(planet, aim, ridge(aim)),

    land(aim) {
      const { base, lift } = ridge(aim);

      return planet.radius + (base + lift) * planet.relief;
    },
  };
}

export function planFor(job) {
  const { crust, hub, planet, ridges } = job;
  const { land, pathAt } = landOf(job);
  const top = land(hub.at);
  const site = makeSite({ at: hub.at, top, land, radius: planet.radius });
  const roads = roadsFrom(ridges.network, hub, site.readPlace);
  const seaAboveTop = planet.sea > -5 ? planet.radius + planet.sea * planet.relief - top : NO_SEA;

  return planCave(site, { id: hub.id, seed: crust.seed, roads, seaAboveTop, planet, pathAt });
}

const comesUp = (land) => (tube) =>
  [0, 0.5, 1].some((share) => {
    const at = along(tube.from, tube.way, share);
    const wide = tube.wide + (tube.wideEnd - tube.wide) * share;

    return land(unit(at)) - size(at) - wide < NEAR_THE_TOP;
  });

function lampsOf(plan, decor, colors) {
  const lamps = Object.entries(decor).flatMap(([kind, spots]) => {
    const power = powerOf(plan.theme, kind);

    return power
      ? spots.map(({ at, out, size: big, lamp }) => ({
          at: along(at, out, 1.5),
          power: power * (0.6 + big),
          color: colors.lamps[lamp],
        }))
      : [];
  });
  if (plan.pool) {
    const { at, up, wide } = plan.pool;
    lamps.push({ at: along(at, up, 2.5), power: wide * 0.2, color: colors.pool });
  }

  return lamps;
}

function bakeOn(spots, { grid, lit }) {
  const baked = new Float32Array(spots.length * CHANNELS);
  spots.forEach(({ at, out }, i) => {
    baked.set(lightAt(lit, grid.from(along(at, out, OFF_THE_WALL))), i * CHANNELS);
  });

  return baked;
}

function bakeOnSkin({ creases, ...skin }, light) {
  const baked = bakeOn(spotsOfSkin(skin), light);
  creases.forEach((crease, id) => {
    baked[id * CHANNELS + TOWARD + 3] *= crease;
  });

  return baked;
}

const spotsOfSkin = ({ places, normals, depths }) =>
  Array.from(depths, (_, id) => ({
    at: Array.from(places.subarray(id * 3, id * 3 + 3)),
    out: Array.from(normals.subarray(id * 3, id * 3 + 3)),
  }));

export function buildCave(job) {
  const plan = planFor(job);
  if (!plan) {
    return null;
  }

  const { land, frostAt } = landOf(job);
  plan.surface = plan.tubes.filter(comesUp(land));
  const { grid, skin } = skinWithDepth(plan, { land, frostAt });
  const colors = caveColors(plan.theme);
  const decor = scatterDecor(plan, skin);
  const lit = lightCave(plan, grid, lampsOf(plan, decor, colors));

  return {
    plan,
    skin,
    colors,
    decor: Object.fromEntries(
      Object.entries(decor).map(([kind, spots]) => [
        kind,
        { spots, light: bakeOn(spots, { grid, lit }) },
      ]),
    ),
    light: bakeOnSkin(skin, { grid, lit }),
    lit,
  };
}
