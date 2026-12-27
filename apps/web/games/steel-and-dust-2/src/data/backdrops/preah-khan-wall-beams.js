// gold dust in a shaft of light, a pixel wide each; `slope`: how the shaft leans
export const goldDust = (slope, beam) => ({
  ...{ kind: 'beamMotes', plane: 'front', slope, beams: [beam], ride: false },
});
