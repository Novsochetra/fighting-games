import { mix } from '../lib/scalar.js';

// The same 4x4 pattern the world is dithered with, so the cards belong to the picture under them.
const THRESHOLDS = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5].map(
  (step) => (step + 0.5) / 16,
);

const thresholdAt = (x, y) => THRESHOLDS[(y & 3) * 4 + (x & 3)];

const shapes = (pixels) => ({
  line: ([fromX, fromY], [uptoX, uptoY], color) => {
    const longest = Math.max(Math.abs(uptoX - fromX), Math.abs(uptoY - fromY));
    const steps = Math.min(1500, Math.max(1, Math.ceil(longest)));
    for (let i = 0; i <= steps; i++) {
      const share = i / steps;
      pixels.dot(Math.round(mix(fromX, uptoX, share)), Math.round(mix(fromY, uptoY, share)), color);
    }
  },

  disc: (middleX, middleY, radius, color) => {
    for (let y = -Math.floor(radius); y <= radius; y++) {
      const half = Math.floor(Math.sqrt(radius * radius - y * y + 0.6));
      pixels.run(middleX - half, middleY + y, half * 2 + 1, color);
    }
  },

  ring: (middleX, middleY, radius, color) => {
    const count = Math.ceil(radius * 7);
    for (let i = 0; i < count; i++) {
      const angle = (i / count) * Math.PI * 2;
      const x = Math.round(middleX + Math.sin(angle) * radius);
      pixels.dot(x, Math.round(middleY - Math.cos(angle) * radius), color);
    }
  },

  frame: ([x, y, width, height], color) => {
    pixels.run(x, y, width, color);
    pixels.run(x, y + height - 1, width, color);
    pixels.box([x, y, 1, height], color);
    pixels.box([x + width - 1, y, 1, height], color);
  },
});

const layers = (pixels) => ({
  shade: ([x, y, width, height], { color, density }) => {
    for (let row = Math.max(0, y | 0); row < Math.min(pixels.height, y + height); row++) {
      for (let column = Math.max(0, x | 0); column < Math.min(pixels.width, x + width); column++) {
        if (thresholdAt(column, row) < density) {
          pixels.dots[row * pixels.width + column] = color;
        }
      }
    }
  },

  uncover: (share) => {
    const { width, height, dots } = pixels;
    for (let y = 0; y < height; y++) {
      const front = share * 1.7 - 0.1 - (y / height) * 0.3;
      for (let x = 0; x < width; x++) {
        if (dots[y * width + x] !== 0 && (front - x / width) * 4 < thresholdAt(x, y)) {
          dots[y * width + x] = 0;
        }
      }
    }
  },

  lay: (other, { across = 0, down = 0 }) => {
    const { width, height, dots } = pixels;
    const [first, last] = [Math.max(0, -across), Math.min(width, width - across)];
    for (let row = Math.max(0, -down); row < Math.min(height, height - down); row++) {
      const shift = down * width + across;
      for (let at = row * width + first, upto = row * width + last; at < upto; at++) {
        if (other.dots[at] !== 0) {
          dots[at + shift] = other.dots[at];
        }
      }
    }
  },
});

// Every menu and dial is plotted dot by dot into one buffer: a canvas's own shapes come out smooth.
export function createPixels(canvas) {
  const context = canvas.getContext('2d');
  let image = null;

  const pixels = {
    width: 0,
    height: 0,
    dots: null,
    document: canvas.ownerDocument,

    dot: (x, y, color) => {
      if (x >= 0 && y >= 0 && x < pixels.width && y < pixels.height) {
        pixels.dots[(y | 0) * pixels.width + (x | 0)] = color;
      }
    },

    run: (x, y, length, color) => {
      const row = Math.round(y);
      const left = Math.max(0, Math.round(x));
      const right = Math.min(pixels.width, Math.round(x + length));
      if (row >= 0 && row < pixels.height && right > left) {
        pixels.dots.fill(color, row * pixels.width + left, row * pixels.width + right);
      }
    },

    box: ([x, y, width, height], color) => {
      const bottom = Math.round(y + height);
      for (let row = Math.round(y); row < bottom; row++) {
        pixels.run(x, row, width, color);
      }
    },

    resize: (width, height) => {
      Object.assign(canvas, { width, height });
      image = context.createImageData(width, height);
      Object.assign(pixels, { width, height, dots: new Uint32Array(image.data.buffer) });
    },

    clear: () => pixels.dots.fill(0),
    show: () => context.putImageData(image, 0, 0),
  };

  return Object.assign(pixels, shapes(pixels), layers(pixels));
}
