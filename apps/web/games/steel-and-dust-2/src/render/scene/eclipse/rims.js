// the edge a picture turns to a low sun at its upper left, a pixel wide and half as bright a second pixel in: the
// picture less itself set one pixel down and to the right, worked out once
function edgeOf(createCanvas, picture, { inset, color }) {
  const canvas = createCanvas(picture.width, picture.height);
  const context = canvas.getContext('2d');

  context.drawImage(picture, inset, inset);
  context.globalCompositeOperation = 'destination-out';
  context.drawImage(picture, inset + 1, inset + 1);
  if (inset) {
    context.globalCompositeOperation = 'destination-in';
    context.drawImage(picture, 0, 0);
  }

  context.globalCompositeOperation = 'source-in';
  context.fillStyle = color;
  context.fillRect(0, 0, picture.width, picture.height);
  context.globalCompositeOperation = 'source-over';

  return canvas;
}

const INNER = 0.45;
const CUT = 2;

// a stretch of road is `cut` from the one before it, and from the tall walls that go on over the screen's top: a cut
// side is no edge, so the light leaves it dark
export function rimOf(createCanvas, picture, { colors, cut = false }) {
  const [outer, inner] = colors;
  const rim = edgeOf(createCanvas, picture, { inset: 0, color: outer });

  const context = rim.getContext('2d');
  context.globalAlpha = INNER;
  context.drawImage(edgeOf(createCanvas, picture, { inset: 1, color: inner }), 0, 0);
  context.globalAlpha = 1;

  if (cut) {
    context.clearRect(0, 0, CUT, picture.height);
    context.clearRect(0, 0, picture.width, CUT);
  }

  return rim;
}

export function keptRim(eclipse, picture, look) {
  if (!eclipse.rims.has(picture)) {
    eclipse.rims.set(picture, rimOf(eclipse.createCanvas, picture, look));
  }

  return eclipse.rims.get(picture);
}
