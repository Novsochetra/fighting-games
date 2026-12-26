// the air the zones under the open sky share: shafts that all lean one way, dust that drifts low and thickens
// when something great comes down, birds that fly across

// [x of its middle, top row, picture, parallax]: a slow breath, each on its own beat
export const shaftsAt = (plane, shafts, alpha = 0.34) => ({
  kind: 'lightSprites',
  plane,
  stirs: 1.6,
  lights: shafts.map(([x, y, name, parallax], i) => ({
    name,
    ...{ x, y, parallax, alpha, depth: 0.2, pulse: 420 + i * 70 },
  })),
});

const dust = (name, fields) => ({ name, fade: true, stirs: 2.4, ...fields });

export const dustBack = (offsetY, alpha = 0.2) =>
  dust('dust-low-back', { parallax: 0.5, drift: 0.12, order: 0.5, alpha, offsetY });

export const dustFront = (offsetY, alpha = 0.16) =>
  dust('dust-low-front', { parallax: 1.15, drift: 0.2, alpha, offsetY });

const FLOWN = {
  greatEgret: {
    frames: ['great-egret-0', 'great-egret-1', 'great-egret-2', 'great-egret-3'],
    period: 9,
  },
  egret: { frames: ['egret-fly-0', 'egret-fly-1', 'egret-fly-2', 'egret-fly-3'], period: 8 },
};

export const birdsAcross = (trails, parallax, kind = 'greatEgret') => ({
  kind: 'seaTrails',
  plane: 'back',
  color: 'bird',
  trails: trails.map((trail) => ({
    ...FLOWN[kind],
    blend: 'source-over',
    solid: true,
    parallax,
    ...trail,
  })),
});
