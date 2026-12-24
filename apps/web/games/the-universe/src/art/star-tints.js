// Red, green and blue as shares of a star's own light: above 1 brightens it.
export const OLD_STARS = [1.2, 0.86, 0.66];
export const YOUNG_STARS = [0.9, 1, 1.2];
export const PLANET_RING = [0.55, 0.8, 1];
export const BLUE_GIANT = { cool: [0.16, 0.48, 1.35], hot: [0.5, 1, 1.6], rim: [0.25, 0.7, 1.6] };

export const tintInShader = (tint) => `vec3(${tint.map((share) => share.toFixed(3)).join()})`;
