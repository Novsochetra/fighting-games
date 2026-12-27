const beats = (name, count) => Array.from({ length: count }, (_, i) => `${name}-${i}`);

const played = (name, order) => ({ file: `${name}-0`, frames: order.map((i) => `${name}-${i}`) });

// what lives in the galleries now that nobody does: each goes as the hero comes near
export const GALLERY_LIFE = {
  // the oil lamp of the right hall: its flame as painted, a pixel higher, as painted, a pixel lower
  'oil-bracket': { ...played('gallery/oil-bracket', [0, 1, 0, 2]), period: 8 },
  'myna-rest': {
    file: 'road/myna-0',
    frames: beats('road/myna', 4),
    period: 5,
    bolts: { near: 80, rests: 1, wings: 3, speed: 2.2, rise: 1.3 },
  },
};
