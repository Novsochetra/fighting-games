// the pieces the zones' air is put together from. Rows are screen rows; a perch's `x` is the zone's
// offset, and what lies on a plane of its own `parallax` is counted as that layer is laid
export const seq = (name, count) => Array.from({ length: count }, (_, i) => `${name}-${i}`);

export const EGRET = seq('bc-egret', 8);
export const EGRET_MID = seq('bc-egret-mid', 8);
export const EGRET_FAR = seq('bc-egret-far', 8);
export const SWALLOW = seq('bc-swallow', 4);
export const DOVE = seq('bc-dove', 8);
export const DUSK = seq('bc-dusk', 8);
const GLOW = seq('bc-glow', 3);
export const flight = (plane, parallax, birds) => ({ kind: 'bcFlight', plane, parallax, birds });

// one lead bird's line flown by several, each so far behind and off it: [dx, dy, phase]
export const flock = (lead, spread) =>
  spread.map(([dx, dy, phase]) => ({
    ...lead,
    from: [lead.from[0] + dx, lead.from[1] + dy],
    to: [lead.to[0] + dx, lead.to[1] + dy],
    phase,
  }));

export const perched = (perches, extra = {}) => ({
  kind: 'bcPerch',
  plane: 'road',
  perches,
  ...extra,
});

export const fluttering = (things, extra = {}) => ({
  kind: 'bcFlutter',
  plane: 'front',
  things,
  ...extra,
});

export const falling = (falls, extra = {}) => ({ kind: 'bcFall', plane: 'front', falls, ...extra });

export const loops = (plane, list, extra = {}) => ({
  kind: 'loops',
  plane,
  loops: list,
  ...extra,
});

export const play = (name, count, spot) => ({ frames: seq(name, count), period: 7, ...spot });

export const fireflies = (swarms, extra = {}) => ({
  kind: 'bcFireflies',
  plane: 'front',
  frames: GLOW,
  swarms,
  ...extra,
});

const PICTURES = new Set(['frames', 'shut']);

export function picturesOf(air) {
  if (Array.isArray(air)) {
    return air.flatMap(picturesOf);
  }

  if (!air || typeof air !== 'object') {
    return [];
  }

  return Object.entries(air).flatMap(([key, value]) =>
    PICTURES.has(key) ? value : picturesOf(value),
  );
}
