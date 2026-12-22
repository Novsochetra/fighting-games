// a kit of its own material darkens toward its own shade (its `shade`, named in the road's
// `kitShades`), not the road's
export function stretchShading(shading, shade) {
  const color = shade.kits?.[shading?.shade] ?? shade.color;

  return { ...shading, color, rimColor: shade.rim };
}

export const groundShade = ({ shadow, rim, kitShades }) => ({
  color: shadow,
  rim,
  kits: kitShades,
});
