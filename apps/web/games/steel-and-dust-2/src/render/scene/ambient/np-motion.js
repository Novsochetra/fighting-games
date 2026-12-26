export const lerp = (from, to, share) => from + (to - from) * share;
export const heading = (delta) => (delta < 0 ? -1 : 1);
