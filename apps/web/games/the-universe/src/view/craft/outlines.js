export const SEAM_WIDTH = 0.045;

export const sided = (outline, side) => outline.map(([across, along]) => [side * across, along]);

export const mirroredOutline = (half) => [...half, ...sided([...half].reverse(), -1)];
