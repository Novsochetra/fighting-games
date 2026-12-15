import { clamp } from '../../lib/math.js';
import { isFightOver } from '../../sim/stage/loot-time.js';

const brokeAt = new WeakMap();
const FADE = 150;
const THIN = 0.8;

export function daybreakAge(game) {
  if (!game || !isFightOver(game)) {
    if (game) {
      brokeAt.delete(game);
    }

    return -1;
  }

  if (!brokeAt.has(game)) {
    brokeAt.set(game, game.tickCount);
  }

  return game.tickCount - brokeAt.get(game);
}

export function daybreakShare(game, daybreak) {
  if (!daybreak) {
    return 0;
  }

  const age = daybreakAge(game);

  return age < 0 ? 0 : clamp(age / (daybreak.fade ?? FADE), 0, 1);
}

export const daybreakOf = (zoneScenes, zone) => zoneScenes?.byName[zone?.scene]?.daybreak ?? null;

// a wisp of the smoke stays, so the fires read as just put out rather than never lit
export function thinnedBy(daybreak, layer, share) {
  return daybreak?.thin?.includes(layer.name) ? 1 - THIN * share : 1;
}

// sparks are drawn at full strength by their own effect and cannot be faded, so they stop at once
export function quenchAir(effects, { daybreak, share }) {
  const quench = daybreak?.quench;
  if (!quench || share <= 0) {
    return effects;
  }

  return effects.flatMap((effect) => {
    if (!quench.includes(effect) && !quench.includes(effect.color)) {
      return [effect];
    }

    if (effect.lights) {
      const lights = effect.lights.map((light) => ({ ...light, alpha: light.alpha * (1 - share) }));

      return [{ ...effect, lights }];
    }

    return share < 0.5 ? [effect] : [];
  });
}

export function daybreakLook(game, { zoneScenes, dress }) {
  const scenes = Object.values(zoneScenes?.byName ?? {});
  const douse = scenes.find((scene) => scene.daybreak?.douse)?.daybreak.douse;

  return douse ? { age: daybreakAge(game), ...douse, out: dress?.[douse.out] ?? null } : null;
}
