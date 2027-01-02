import { AFLOAT, outOfTime } from '../bob.js';

// a piece of the near scenery stands where its painting has it, whatever the camera does: `left` is
// the painting's first column from the zone's left wall, and a piece is [name, column, top row]
const nearOf =
  (left) =>
  ([name, x, top, rest]) => ({
    name: `ts-${name}`,
    parallax: 1,
    anchor: 'zone',
    once: true,
    shiftX: left + x,
    offsetY: top,
    ...rest,
  });

export const sceneOf = (left) => {
  const near = nearOf(left);
  const standing = (pieces) => pieces.map(near);
  const afloat = (rafts) =>
    rafts.flatMap((pieces, i) =>
      pieces.map((piece) => ({ ...near(piece), bob: AFLOAT, bobAt: outOfTime(i) })),
    );

  // a strip of water as long as its zone, and the same strip turned round past its ends, so the two
  // meet column on column; its rows slip a pixel to and fro
  const water = (name, { width, top, sides, ...ripple }) => {
    const strip = { fade: true, ripple: { top: 0, amount: 1, ...ripple } };
    const past = sides.map((side) => [`${name}-turned`, side * width, top, strip]);

    return [[name, 0, top, strip], ...past].map(near);
  };

  return { standing, afloat, water };
};

// the houses half way to the far shore, their picture side by side as often as the zone is long; the
// one after next would be let in early by a picture of the next zone's, so each is laid by itself
export const halfWay = (name, { width, top, shiftX, parallax = 0.3 }) =>
  [-1, 0, 1].map((place) => ({
    name,
    parallax,
    anchor: 'zone',
    once: true,
    fade: true,
    shiftX: shiftX + place * width,
    offsetY: top,
  }));

const TONES = [1, 0.8, 0.6, 0.8];

// a light's `x` and `y` are the middle of its picture's top row
export const breathing = (plane, lights) => ({
  kind: 'lightSprites',
  plane,
  lights: lights.map((light) => ({ alpha: 1, blend: 'source-over', tones: TONES, ...light })),
});

// light on the open water, in the stretches the plants at the screen's foot leave free
export const waterGlints = (left, { spans, color }) =>
  spans.map(([from, to], i) => ({
    kind: 'glints',
    plane: 'over',
    color,
    onWater: true,
    stays: true,
    drift: 1,
    count: Math.round((to - from) / 44),
    top: 201,
    bottom: 213,
    left: left + from,
    span: to - from,
    seed: 40 * i,
  }));
