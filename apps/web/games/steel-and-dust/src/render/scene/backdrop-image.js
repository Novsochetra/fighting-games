const DIRECTORY = 'assets/backdrops/';

// one picture of a road's backdrop, under assets/backdrops/: it settles once it has loaded or
// failed, so a missing file leaves the road without it instead of holding the loading screen up
export function loadBackdropImage({ createImage, baseUrl }, path) {
  const piece = { image: createImage(), ready: false, settled: false };
  piece.image.onload = () => Object.assign(piece, { ready: true, settled: true });
  piece.image.onerror = () => {
    piece.settled = true;
  };
  piece.image.src = `${baseUrl}${DIRECTORY}${path}`;

  return piece;
}
