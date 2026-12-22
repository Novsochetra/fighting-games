const DIRECTORY = 'assets/backdrops/';

// one picture of a road's backdrop, under assets/backdrops/: it settles once it has loaded or
// failed, so a missing file leaves the road without it instead of holding the loading screen up;
// `prepare` runs on load, before the picture counts as ready
export function loadBackdropImage({ createImage, baseUrl }, path, prepare = () => {}) {
  const piece = { image: createImage(), ready: false, settled: false };
  piece.image.onload = () => {
    prepare(piece);
    Object.assign(piece, { ready: true, settled: true });
  };
  piece.image.onerror = () => {
    piece.settled = true;
  };
  piece.image.src = `${baseUrl}${DIRECTORY}${path}`;

  return piece;
}

// the face of a step whose high ground is on the left; its mirror image is made once, on load,
// for the faces that look the other way
export function loadCliff(loaders, folder, name = 'cliff') {
  const cliff = loadBackdropImage(loaders, `${folder}/${name}.png`, (loaded) => {
    const { width, height } = loaded.image;
    loaded.mirrored = loaders.createCanvas(width, height);
    const context = loaded.mirrored.getContext('2d');
    context.setTransform(-1, 0, 0, 1, width, 0);
    context.drawImage(loaded.image, 0, 0);
  });

  // until it has loaded there is no mirror image yet
  cliff.mirrored ??= null;

  return cliff;
}
