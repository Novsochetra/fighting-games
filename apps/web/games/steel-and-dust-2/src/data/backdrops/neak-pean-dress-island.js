// as wide as the screen, from the paving's top row to the last: the lake behind the arches, then the
// paving, the kerb with its sunken steps and the great tree's roots over them
export const NEAK_PEAN_ISLAND_STONE = {
  'is-waterline': { file: 'island-waterline', anchor: 'left', sink: 80 },
  'is-joins': { anchor: 'left', sink: 80 },
  // the same stone past the screen's two sides, for when the camera shakes: `live`, since a zone's
  // laid picture ends at its own columns
  'is-edge-left': { anchor: 'left', sink: 80, live: true },
  'is-edge-right': { anchor: 'left', sink: 80, live: true },
};
