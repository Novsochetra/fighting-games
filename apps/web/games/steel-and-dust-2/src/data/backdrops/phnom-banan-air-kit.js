// how Phnom Banan's air is written: rows are the screen's (the road's line is 184), x an offset from
// the zone's left wall on the plane's own parallax
export const row = (rise) => 184 - rise;

export const frames = (name, count) => Array.from({ length: count }, (_, i) => `${name}-${i}`);

// the painted beats of a wing: up, half down, down, and up again through the half
export const wingBeat = (name) => [0, 1, 2, 1].map((pose) => `${name}-${pose}`);

// pictures named `times` over, to hold them in a loop
export const held = (name, times) => Array.from({ length: times }, () => name);

export const loops = (plane, ...list) => ({ kind: 'loops', plane, loops: list.flat() });

export const movers = (plane, ...list) => ({ kind: 'npLife', plane, movers: list.flat() });

export const lights = (plane, ...list) => ({
  kind: 'lightSprites',
  plane,
  lights: list.flat(),
  ride: false,
});

export const HIDE_TELL = { kind: 'hideTell', plane: 'front' };

const endsOf = ({ fall }) => [fall?.lip, fall?.foam].filter(Boolean);

function picturesIn({ loops: played = [], movers: moving = [], lights: lit = [] }) {
  const playing = [...played, ...played.flatMap(endsOf), ...moving];
  const shown = playing.flatMap(({ frames: own, poses = {} }) => [
    ...own,
    ...Object.values(poses).flat(),
  ]);

  return [...shown, ...lit.map(({ name }) => name)];
}

// a zone's air with the list of pictures it plays, so each is loaded; `behind` is what moves between
// its far layers, by the name of the layer it passes behind (phnom-banan-air-behind.js)
export function air(ambient, behind = {}) {
  const effects = [...ambient, ...Object.values(behind).flat()];

  return { fx: [...new Set(effects.flatMap(picturesIn))], ambient, behind };
}

// pieces that stand on a plane of their own depth
export const onParallax = (parallax, list) => list.flat().map((piece) => ({ ...piece, parallax }));
