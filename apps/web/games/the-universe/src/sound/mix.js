const SHORE = 18;
const CLOUDS = 170;
const QUIET = { wind: 0, rain: 0, sea: 0, jet: 0, engine: 0, under: 0 };
const SAILING = ['ship', 'deep', 'map', 'warp'];

const limit = (amount) => Math.min(1, Math.max(0, amount));

export function songFor({ mode, isUnder, isStory }) {
  if (isStory) {
    return 'before-stars';
  }

  if (mode === 'ground') {
    return isUnder ? 'under' : 'first-steps';
  }

  return SAILING.includes(mode) ? 'full-sail' : 'drift';
}

function outdoors({ wind, rain, air, height, aboveSea, isFlying, lift, pace }) {
  const gust = 0.08 + wind * 0.5 + limit(height / 400) * 0.3 + limit(pace / 120) * 0.35;

  return {
    ...QUIET,
    wind: limit(gust) * limit(air * 2) * 0.55,
    rain: height < CLOUDS ? rain * 0.6 : 0,
    sea: limit(1 - aboveSea / SHORE) * 0.45,
    jet: isFlying ? 0.22 + Math.abs(lift) * 0.22 : 0,
  };
}

export function loopLevels(scene) {
  if (scene.mode === 'ground') {
    return scene.isUnder ? { ...QUIET, under: 0.7 } : outdoors(scene);
  }

  if (scene.mode === 'flight') {
    return { ...QUIET, engine: 0.55, wind: 0.2 };
  }

  return SAILING.includes(scene.mode)
    ? { ...QUIET, engine: 0.2 + limit(scene.throttle) * 0.4 }
    : QUIET;
}

export const eased = (level, target, dt, seconds) =>
  Math.abs(target - level) < 0.002
    ? target
    : level + (target - level) * (1 - Math.exp((-3 * dt) / seconds));
