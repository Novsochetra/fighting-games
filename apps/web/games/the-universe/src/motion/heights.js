export const EYE_HEIGHT = 1.72;

export const heightsOf = ({ eyes, floor, sea }) => ({
  height: eyes - EYE_HEIGHT - Math.max(floor, sea || 0),
  depth: (sea || 0) - eyes,
  aboveSea: sea ? eyes - sea : Infinity,
});
