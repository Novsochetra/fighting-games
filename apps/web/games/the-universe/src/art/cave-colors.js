const channel = (low, high, share) => {
  const turn = ((share % 1) + 1) % 1;
  if (turn < 1 / 6) {
    return low + (high - low) * 6 * turn;
  }

  if (turn < 1 / 2) {
    return high;
  }

  return turn < 2 / 3 ? low + (high - low) * (2 / 3 - turn) * 6 : low;
};

// squared, as the light of the scene is counted before the screen's own curve
export function tintOf(hue, richness, light) {
  const high = light < 0.5 ? light * (1 + richness) : light + richness - light * richness;
  const low = 2 * light - high;

  return [hue + 1 / 3, hue, hue - 1 / 3].map((share) => channel(low, high, share) ** 2);
}

// teal, blue, violet, magenta, amber and green: the hues that still read as stone when they light it
export const GEM_HUES = [0.5, 0.6, 0.72, 0.8, 0.09, 0.4];
export const ICE_HUES = { from: 0.53, spread: 0.06 };
export const GLOW_HUES = { from: 0.4, spread: 0.16 };
export const LAVA_HUE = 0.05;

const LAVA = [1.5, 0.36, 0.05];

export const LAVA_CRUST = [0.05, 0.018, 0.012];
export const LAVA_WARM = [1.5, 0.16, 0.015];
export const LAVA_HOT = [2.4, 0.8, 0.12];
export const LAVA_SEAM = [0.9, 0.16, 0.02];
export const FROST = [0.62, 0.68, 0.78];
export const ICE_WALL = [0.42, 0.66, 0.86];
export const ICE_FLOOR = [0.34, 0.44, 0.56];
export const ICE_DECOR = [0.34, 0.56, 0.76];
export const STEM = [0.3, 0.29, 0.27];
export const CAVE_DARK = [0.012, 0.015, 0.024];
export const PLAIN_LEAF = [0.1, 0.2, 0.05];

export const mossTint = (leafHue) => tintOf(leafHue - 0.035, 0.5, 0.42);

export function caveColors({ kind, hue }) {
  const looks = {
    crystal: {
      lamps: [tintOf(hue, 0.85, 0.62), tintOf(hue + 0.07, 0.8, 0.6), tintOf(hue - 0.13, 0.8, 0.62)],
      pool: tintOf(hue + 0.05, 0.75, 0.42),
      stone: [0.78, 0.8, 0.9],
    },
    glow: {
      lamps: [
        tintOf(hue, 0.9, 0.56),
        tintOf(hue + 0.09, 0.9, 0.58),
        tintOf(hue + 0.38, 0.75, 0.62),
      ],
      pool: tintOf(hue + 0.06, 0.8, 0.42),
      stone: [0.74, 0.86, 0.84],
    },
    ice: {
      lamps: [tintOf(hue, 0.7, 0.68), tintOf(hue + 0.05, 0.65, 0.72), tintOf(hue + 0.2, 0.5, 0.74)],
      pool: tintOf(hue, 0.7, 0.5),
      stone: [0.82, 1.12, 1.35],
    },
    lava: {
      lamps: [LAVA, [1.3, 0.2, 0.03], [1.6, 0.65, 0.15]],
      pool: LAVA,
      stone: [0.62, 0.5, 0.47],
    },
  };

  return looks[kind];
}
