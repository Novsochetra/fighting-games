const ASSETS = /assets\/.+$/;

// a picture made while the game runs (a kit laid out anew) has no file of its own
export const fileOf = (image) => image?.src?.match(ASSETS)?.[0] ?? null;

export const pictureName = (file) =>
  file && file.replace(/^assets\/backdrops\//, '').replace(/\.png$/, '');

const kitImages = ({ kits = {} } = {}) =>
  Object.values(kits).flatMap((kit) =>
    [kit.atlas ?? kit.image, kit.fill?.image, kit.fringe?.image, kit.block?.image, kit.cap?.image]
      .concat(kit.tops?.image, kit.ends?.image)
      .filter(Boolean),
  );

const layerImages = ({ zoneScenes }) =>
  Object.values(zoneScenes?.byName ?? {}).flatMap(({ plate, layers, fronts }) =>
    [plate, ...layers, ...fronts].filter(Boolean).map(({ image }) => image),
  );

// the game keeps no record of the painting a picture came from or of its run through Pixelize, so both
// are null
export function pictureData({ backdrop, things }) {
  const files = [
    ...kitImages(backdrop.tiles ?? {}).map(fileOf),
    ...layerImages(backdrop).map(fileOf),
    ...things.map(({ file }) => file),
  ];

  return [...new Set(files.filter(Boolean))]
    .toSorted()
    .map((file) => ({ name: pictureName(file), file, painting: null, pixelized: null }));
}
