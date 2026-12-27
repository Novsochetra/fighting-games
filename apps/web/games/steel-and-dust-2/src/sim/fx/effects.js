export function addRing(game, { x, y, color, big }) {
  game.effects.push({ kind: 'ring', x, y, time: 0, duration: big ? 16 : 12, color, big });
}

export function addSpeedLines(game, x, y) {
  game.effects.push({
    kind: 'lines',
    x,
    y,
    time: 0,
    duration: 9,
    seed: (Math.random() * 1000) | 0,
  });
}

export function addImpact(game, { x, y, big, color, bladed, direction }) {
  game.effects.push({
    kind: 'impact',
    x,
    y,
    time: 0,
    duration: big ? 12 : 9,
    big,
    color,
    bladed,
    direction: direction || 1,
  });
}

// the line an iai cut leaves through its target, drawn long and thin across the body
export function addCutLine(game, { x, y, angle, color }) {
  game.effects.push({ kind: 'cut', x, y, angle, color, time: 0, duration: 12 });
}

// one great curved slash across the whole field, through (x, y), as an ultimate's cuts all land
export function addScreenCut(game, { x, y, angle, color }) {
  game.effects.push({ kind: 'screenCut', x, y, angle, color, time: 0, duration: 16 });
}

export function addFloatText(game, { x, y, text, color, ...more }) {
  game.floaters.push({ x, y, text, color, time: 0, big: true, ...more });
}

// a `stamp` banner is a mission's title card, its letters stamped in one by one; `x` is the middle of a
// name that stands clear of who it names, in the picture, and it slides in from when it is shown, or a picture
// taken later would have it over them. `place` sets one down elsewhere in the picture, at its own size, and a
// `low` one is written under the fight
export function showBanner(game, { text, color, time, sub, stamp, low, x, place }) {
  const aside = x === undefined ? {} : { x, startTime: time };
  game.banner = { text, color, time, sub, stamp, low, place, ...aside, age: 0 };
}
