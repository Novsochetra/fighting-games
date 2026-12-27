// a boss's own wind (a move's `gale`: { strength, ticks, warn }), blowing the way he faces: it is
// seen coming for `warn` ticks, then pushes for `ticks`, whatever the zone's own wind is doing. It
// ends with him
export function raiseGale(game, boss, { gale }) {
  const from = game.tickCount + (gale.warn ?? 0);

  game.gale = {
    from,
    boss,
    warn: gale.warn ?? 0,
    until: from + gale.ticks,
    strength: gale.strength * boss.facing,
  };
}

export function calmGale(game) {
  game.gale = null;
}

const isBlowing = (gale, tick) =>
  tick < gale.until && tick >= gale.from - gale.warn && gale.boss.state !== 'ko';

// the wind's state (wind.js) while a gale is up, or null
export function galeState({ gale, tickCount }) {
  if (!gale || !isBlowing(gale, tickCount)) {
    return null;
  }

  const { from, until, warn, strength } = gale;
  const side = Math.sign(strength);
  if (tickCount < from) {
    const age = tickCount - from + warn;

    return { phase: 'warning', strength: 0, share: age / warn, age, since: age, side };
  }

  const age = tickCount - from;

  return { phase: 'gusting', strength, share: age / (until - from), age, since: warn + age, side };
}
