import { loadBackdropImage } from '../backdrop-image.js';

// a road with a rising flood (`flood: true`) keeps its water among its backdrop's `fx`: one sheet
// for each look (`floodLooks`, by the names of the scenes it lies in), and what it lays on any of
// them: the gaps in what it mirrors, a wall's wet foot, and the wave at the foot of a fall
export function loadFlood(loaders, { flood, folder, floodLooks = [] }) {
  if (!flood) {
    return null;
  }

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

export const floodPieces = (art) =>
  art
    ? [...Object.values(art.looks), art.mirror, art.wet, art.standing].filter(
        (piece) => piece?.image,
      )
    : [];
