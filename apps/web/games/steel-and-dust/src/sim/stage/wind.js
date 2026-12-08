import { currentZone } from './mission.js';

const CALM = { phase: 'calm', strength: 0, share: 0 };

// where the zone's wind is in its beat, from the clock alone so a replay blows the same: calm,
// warning (the gust is coming) or gusting, and how far through that part it is; it blows on its
// beat whether a wave is fighting there or not
export function windState(game) {
  const wind = currentZone(game)?.wind ?? null;
  if (!wind) {
    return CALM;
  }

  const beat = game.tickCount % wind.period;
  const gustAt = wind.period - wind.gust;
  if (beat >= gustAt) {
    return { phase: 'gusting', strength: wind.strength, share: (beat - gustAt) / wind.gust };
  }

  const warnAt = gustAt - wind.warn;

  return beat >= warnAt
    ? { phase: 'warning', strength: 0, share: (beat - warnAt) / wind.warn }
    : CALM;
}

const sheltered = (wind, x) => wind.cover.some(([from, to]) => x >= from && x <= to);

// a gust pushes every fighter standing on open ground; one in the air, under cover or still
// invincible (just hauled out of a fall) rides it out
export function updateWind(game) {
  const state = windState(game);
  if (state.phase !== 'gusting') {
    return;
  }

  const wind = currentZone(game).wind;
  for (const fighter of game.fighters) {
    const steady = fighter.airborne || fighter.state === 'ko' || fighter.invincible > 0;
    if (!steady && !sheltered(wind, fighter.x)) {
      fighter.x += state.strength;
    }
  }
}
