import { WADE_COLORS } from '../../art/lake-colors.js';
import { PAINTED_THEMES } from '../../art/painted-themes/index.js';
import { VIEW_WIDTH } from '../../config.js';
import { PAINTED_BACKDROPS } from '../../data/backdrops/index.js';
import { MISSIONS } from '../../data/missions/index.js';
import { channels } from '../../lib/color.js';
import { shareOver } from '../../lib/math.js';
import { sceneSpan } from './zone-scenes.js';

// the water goes over into the next zone's along the same half screen as the zones' grades do, in steps too small to see
const TURN = VIEW_WIDTH / 2;
const STEPS = 12;

const MISSION_OF = new Map(MISSIONS.map(({ theme }, index) => [theme, index]));

function mixedColor(from, to, share) {
  const ends = channels(to);
  const between = channels(from).map((channel, i) => channel + (ends[i] - channel) * share);

  return `#${between.map((channel) => Math.round(channel).toString(16).padStart(2, '0')).join('')}`;
}

function mixed(from, to, share) {
  if (typeof from === 'string') {
    return mixedColor(from, to, share);
  }

  if (typeof from === 'number') {
    return Math.round(from + (to - from) * share);
  }

  if (Array.isArray(from)) {
    return from.map((part, i) => mixed(part, to[i], share));
  }

  const parts = Object.entries(from).map(([name, part]) => [name, mixed(part, to[name], share)]);

  return Object.fromEntries(parts);
}

function stepsBetween(own, next) {
  if (own === next) {
    return [own];
  }

  const [from, to] = [own, next].map((set) => ({ wade: WADE_COLORS, ...set }));
  const between = Array.from({ length: STEPS - 1 }, (_, i) => mixed(from, to, (i + 1) / STEPS));

  return [own, ...between, next];
}

// along which of its road: a scene may name the place, in its zone's own offsets (`poolTurn`)
function turnOf(mission, index) {
  const { left, scene } = mission.zones[index];
  const own = PAINTED_BACKDROPS[mission.theme].scenes?.[scene]?.poolTurn;
  const { to } = sceneSpan(mission, index);

  return own ? own.map((offset) => left + offset) : [to - TURN, to];
}

// what each zone's water goes over into, or null on a road where none has colours of its own. A ride leads out of a zone
// with an `exit`, and nobody sees both waters
function layWaters(mission) {
  const { zones, theme } = mission;
  const { pool, pools } = PAINTED_THEMES[theme];
  const scenes = PAINTED_BACKDROPS[theme]?.scenes;
  const sets = zones.map(({ scene }) => pools?.[scenes?.[scene]?.pool] ?? pool);
  if (sets.every((set) => set === pool)) {
    return null;
  }

  return zones.map(({ exit }, index) => {
    const next = exit ? sets[index] : (sets[index + 1] ?? sets[index]);

    return { turn: turnOf(mission, index), steps: stepsBetween(sets[index], next) };
  });
}

// every frame asks for them, and the map tour lays a mission out anew as it is edited
const watersOn = new WeakMap();

function watersOf(mission) {
  if (!watersOn.has(mission)) {
    watersOn.set(mission, layWaters(mission));
  }

  return watersOn.get(mission);
}

// the colours of the water with the screen's middle at `middle`: the theme's `pool`, or in a zone whose scene names one
// (`pool`), that of the theme's `pools`
export function poolColors(theme, middle) {
  const mission = MISSIONS[MISSION_OF.get(theme)];
  const waters = mission ? watersOf(mission) : null;
  if (!waters) {
    return PAINTED_THEMES[theme]?.pool;
  }

  let index = 0;
  while (index < waters.length - 1 && middle >= waters[index].turn[1]) {
    index++;
  }

  const { turn, steps } = waters[index];

  return steps[Math.floor(shareOver(turn, middle) * (steps.length - 1))];
}

// and of what stirs it: the rings round whoever wades, the splash of a stone
export const wadeColors = (theme, middle) => poolColors(theme, middle)?.wade ?? WADE_COLORS;
