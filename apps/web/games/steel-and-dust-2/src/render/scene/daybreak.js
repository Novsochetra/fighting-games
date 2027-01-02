import { clamp } from '../../lib/math.js';
import { isStormGoing } from '../../sim/bosses/pressure-king/end.js';
import { isFightOver } from '../../sim/stage/loot-time.js';

const brokeAt = new WeakMap();
const FADE = 150;
const THIN = 0.8;

export function daybreakAge(game) {
  if (!game || !isFightOver(game) || isStormGoing(game.boss)) {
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

// how far the air after the fight has come in, over a daybreak's `airIn` ticks; without them it is there at once
export function airInShare(game, daybreak) {
  return daybreak?.airIn ? clamp(daybreakAge(game) / daybreak.airIn, 0, 1) : 1;
}

export const daybreakOf = (zoneScenes, zone) => zoneScenes?.byName[zone?.scene]?.daybreak ?? null;

// a wisp of the smoke stays, so the fires read as just put out rather than never lit; what the new sky has no more of goes
// whole (`clears`)
export function thinnedBy(daybreak, layer, share) {
  if (daybreak?.clears?.includes(layer.name)) {
    return 1 - share;
  }

  return daybreak?.thin?.includes(layer.name) ? 1 - THIN * share : 1;
}

// rain does not stop at once: drop by drop there is less of it (`eases`, the kinds of air that do)
export const easedAir = (effects, { daybreak, share }) =>
  daybreak?.eases && share > 0
    ? effects.map((effect) =>
        daybreak.eases.includes(effect.kind)
          ? { ...effect, count: Math.round(effect.count * (1 - share)) }
          : effect,
      )
    : effects;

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
