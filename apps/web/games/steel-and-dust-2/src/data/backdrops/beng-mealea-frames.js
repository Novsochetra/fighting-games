export const numbered = (name, count) => Array.from({ length: count }, (_, i) => `${name}-${i}`);

// `order` is a digit a frame: `0102`
export const ordered = (name, order) => [...order].map((frame) => `${name}-${frame}`);
