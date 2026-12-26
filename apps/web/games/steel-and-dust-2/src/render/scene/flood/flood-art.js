import { loadBackdropImage } from '../backdrop-image.js';
import { clearPieces, loadClear } from '../clear-water/clear-art.js';

// a road with a rising flood (`flood: true`) keeps its water among its backdrop's `fx`: one sheet
// for each look (`floodLooks`, by the names of the scenes it lies in), and what it lays on any of
// them: the gaps in what it mirrors, a wall's wet foot, and the wave at the foot of a fall. One that is
// seen into (`clearWater`) has pictures of its own (../clear-water/)
export function loadFlood(loaders, spec) {
  const { flood } = spec;
  if (!flood) {
    return null;
  }

  if (spec.clearWater) {
    return loadClear(loaders, spec);
  }

  const { folder, floodLooks = [] } = spec;
  const load = (file) => loadBackdropImage(loaders, `${folder}/fx/${file}.png`);

  return {
    looks: Object.fromEntries(floodLooks.map((look) => [look, load(`water-${look}`)])),
    mirror: load('flood-mirror'),
    wet: load('flood-wet'),
    standing: load('flood-standing'),
    glass: null,
    kept: null,
    createCanvas: loaders.createCanvas,
  };
}

const siltPieces = (art) =>
  [...Object.values(art.looks), art.mirror, art.wet, art.standing].filter((piece) => piece?.image);

export function floodPieces(art) {
  if (!art) {
    return [];
  }

  return art.clear ? clearPieces(art) : siltPieces(art);
}
