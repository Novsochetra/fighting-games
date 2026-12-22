// a picture as wide as the stretch, drawn on in the world's own columns
export function stretchCanvas(tiles, { from, to }, height) {
  const canvas = tiles.createCanvas(to - from, height);
  const context = canvas.getContext('2d');
  context.imageSmoothingEnabled = false;
  context.translate(-from, 0);

  return { canvas, context };
}
