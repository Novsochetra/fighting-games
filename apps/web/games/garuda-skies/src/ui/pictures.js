import { WORLDS } from '../data/worlds.js';

const ADDRESS = 'assets/maps/';

function readDots(document, image) {
  const canvas = document.createElement('canvas');
  Object.assign(canvas, { width: image.naturalWidth, height: image.naturalHeight });
  const context = canvas.getContext('2d', { willReadFrequently: true });
  context.drawImage(image, 0, 0);
  const { data } = context.getImageData(0, 0, canvas.width, canvas.height);

  return { width: canvas.width, height: canvas.height, dots: new Uint32Array(data.buffer) };
}

// A picture of each world, for the map table: the worlds themselves take a moment to be made.
export function loadPictures(document) {
  const pictures = new Map();

  for (const { id } of WORLDS) {
    const image = document.createElement('img');
    image.addEventListener('load', () => pictures.set(id, readDots(document, image)));
    image.src = `${ADDRESS}${id}.png`;
  }

  return pictures;
}

export function drawPicture(pixels, picture, [x, y, width, height], pan = 0) {
  const scale = Math.min(picture.width / width, picture.height / height);
  const spare = picture.width - width * scale;
  const left = spare * (0.5 + pan * 0.5);
  const top = (picture.height - height * scale) / 2;

  for (let row = Math.max(0, -y); row < height && y + row < pixels.height; row++) {
    const from = Math.floor(top + row * scale) * picture.width;
    for (let column = Math.max(0, -x); column < width && x + column < pixels.width; column++) {
      const dot = picture.dots[from + Math.floor(left + column * scale)];
      pixels.dots[(y + row) * pixels.width + x + column] = dot;
    }
  }
}
