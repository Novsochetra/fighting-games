import { VIEW_WIDTH } from '../../../config.js';
import { missionAt } from '../../../data/missions/index.js';
import { findLast, lastOf } from '../../../lib/lists.js';
import { clamp } from '../../../lib/math.js';
import { rideProgress } from '../../../sim/stage/ride-motion.js';
import { windState } from '../../../sim/stage/wind.js';

const WEATHER = ['rain', 'water', 'cave', 'wind', 'dryWind', 'frogs', 'insects', 'echo'];

const mix = (from, to, share) => from + (to - from) * share;

// a level is one number for the whole zone, or [offset, level] points from its left wall for a
// sound that comes on as one walks (the rain front on the canal), straight from one to the next
export function levelAt(level = 0, offset) {
  if (typeof level === 'number') {
    return level;
  }

  const next = level.findIndex(([at]) => at > offset);
  if (next <= 0) {
    return next < 0 ? lastOf(level)[1] : level[0][1];
  }

  const [[fromAt, from], [toAt, to]] = [level[next - 1], level[next]];

  return mix(from, to, (offset - fromAt) / (toAt - fromAt));
}

// the two zones heard at once and how much of the second: on a ride by how far it has gone, on the
// road between two by how far along it the screen's middle is
export function zonesHeard({ stage, camera }, zones) {
  const { exit, zoneIndex } = stage;
  if (exit?.phase === 'ride' && zones[zoneIndex + 1]) {
    const ends = { from: zones[zoneIndex], to: zones[zoneIndex + 1] };

    return { ...ends, fromX: ends.from.right, toX: ends.to.left, share: rideProgress(exit) };
  }

  const x = camera.x + VIEW_WIDTH / 2;
  const from = findLast(zones, (zone) => zone.left <= x) ?? zones[0];
  const to = zones[zones.indexOf(from) + 1] ?? from;
  const road = to.left - from.right;

  return { from, to, fromX: x, toX: x, share: road > 0 ? clamp((x - from.right) / road, 0, 1) : 0 };
}

const heardAt = (zone, kind, x) => levelAt(zone.ambience?.[kind], x - zone.left);

export const missionWeather = (game) =>
  missionAt(game.missionIndex)?.zones.filter((zone) => zone.ambience) ?? [];

const mostOf = (level = 0) =>
  typeof level === 'number' ? level : Math.max(...level.map(([, each]) => each));

export const loudestWeather = (zones) =>
  Object.fromEntries(
    WEATHER.map((kind) => [kind, Math.max(...zones.map(({ ambience }) => mostOf(ambience[kind])))]),
  );

function gustNow(game) {
  const { phase, share } = windState(game);
  if (phase === 'calm') {
    return 0;
  }

  return phase === 'warning' ? share : clamp((1 - share) * 4, 0, 1);
}

export function weatherAt(game) {
  const silence = Object.fromEntries(WEATHER.map((kind) => [kind, 0]));
  if (game.mode !== 'play' || !missionWeather(game).length) {
    return { ...silence, crickets: 0, thunder: null, calls: null };
  }

  const heard = zonesHeard(game, missionAt(game.missionIndex).zones);
  const { from, to, fromX, toX, share } = heard;
  const between = (kind) => mix(heardAt(from, kind, fromX), heardAt(to, kind, toX), share);
  const levels = Object.fromEntries(WEATHER.map((kind) => [kind, between(kind)]));
  const nearer = share < 0.5 ? from : to;

  return {
    ...levels,
    // crickets are no loop: they are heard a chirp at a time, as a cave's drips are
    crickets: between('crickets'),
    gust: levels.dryWind > 0 ? gustNow(game) : 0,
    thunder: nearer.ambience?.thunder ?? null,
    calls: nearer.ambience?.calls ?? null,
  };
}
