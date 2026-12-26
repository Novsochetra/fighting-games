// linear light, so a lamp can go over 1 where it should glow
export const CLOTH = [1, 1, 1];
export const SEAM = [0.42, 0.42, 0.47];
export const SLATE = [0.17, 0.19, 0.27];
export const GRAPHITE = [0.078, 0.086, 0.13];
export const NAVY = [0.036, 0.042, 0.075];
export const RUBBER = [0.02, 0.023, 0.04];
export const BRASS = [0.95, 0.5, 0.05];

export const WARM_LAMP = [1.75, 1.05, 0.34];
export const SCREEN_BLUE = [0.12, 1.15, 2.6];
export const EAR_BLUE = [0.05, 0.6, 0.95];

export const PLAIN_WHITE = [0.86, 0.82, 0.8];
export const HULL_WHITE = [0.7, 0.655, 0.63];

export const VISOR_GOLD = [0.62, 0.27, 0.022];
export const VISOR_NIGHT = [0.016, 0.024, 0.058];

export const inShader = (color) => `vec3(${color.map((share) => share.toFixed(3)).join()})`;

export const ENGINE_CORE = [1.9, 1.02, 0.16];
export const ENGINE_RING = [0.85, 0.14, 0.004];
export const GLOW = { core: [0.62, 0.27, 0.03], edge: [0.5, 0.13, 0.01] };
export const ION = { core: [1.35, 1.95, 2.7], beam: [0.02, 0.5, 2.5], sheath: [0.3, 0.06, 0.9] };
export const JET = { core: [1.6, 2, 2.3], body: [0.03, 0.75, 2.1], edge: [0.02, 0.14, 0.9] };
export const RING_BLUE = [0.2, 1.5, 1.75];
