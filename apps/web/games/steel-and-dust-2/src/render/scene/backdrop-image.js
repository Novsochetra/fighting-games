const DIRECTORY = 'assets/backdrops/';
// a request a busy server or a weak line drops is made again, or a zone is drawn with a lamp or its
// whole wall missing and nothing says so
const TRIES = 3;

// a picture settles once it has loaded or failed for good, so a missing file leaves the road without it
// instead of holding the loading screen up forever; `prepare` runs on load, before it counts as ready
export function settleOnLoad(piece, url, prepare = () => {}) {
  let left = TRIES;
  piece.image.onload = () => {
    prepare(piece);
    Object.assign(piece, { ready: true, settled: true });
  };
  piece.image.onerror = () => {
    left--;
    if (left > 0) {
      piece.image.src = url;
    } else {
      piece.settled = true;
    }
  };
  piece.image.src = url;
}

export function loadBackdropImage({ createImage, baseUrl }, path, prepare) {
  const piece = { image: createImage(), ready: false, settled: false };
  settleOnLoad(piece, `${baseUrl}${DIRECTORY}${path}`, prepare);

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
