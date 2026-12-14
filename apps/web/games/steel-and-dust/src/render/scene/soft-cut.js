import { VIEW_HEIGHT } from '../../config.js';
import { clamp } from '../../lib/math.js';

const scratches = new WeakMap();

// none where the screen is not a page's canvas (the tests' recording contexts)
export function scratchOf(context) {
  const canvas = context.canvas;
  const page = canvas?.ownerDocument;
  if (!page) {
    return null;
  }

  if (!scratches.has(canvas)) {
    scratches.set(canvas, page.createElement('canvas'));
  }

  const scratch = scratches.get(canvas);
  if (scratch.width !== canvas.width || scratch.height !== canvas.height) {
    scratch.width = canvas.width;
    scratch.height = canvas.height;
  }

  return scratch;
}

export function shownAt(x, { cut, cameraX }) {
  const blendFrom = cut.blendFrom ?? 0;
  const blendTo = cut.blendTo ?? 0;
  const coming = blendFrom ? (x - (cut.from - cameraX - blendFrom / 2)) / blendFrom : 1;
  const going = blendTo ? (cut.to - cameraX + blendTo / 2 - x) / blendTo : 1;

  return clamp(Math.min(coming, going), 0, 1);
}

function fadeMask(target, { cut, cameraX, left, right }) {
  const fromX = cut.from - cameraX;
  const edges = [
    left,
    fromX - (cut.blendFrom ?? 0) / 2,
    fromX + (cut.blendFrom ?? 0) / 2,
    cut.to - cameraX - (cut.blendTo ?? 0) / 2,
    cut.to - cameraX + (cut.blendTo ?? 0) / 2,
    right,
  ].filter((x) => x >= left && x <= right);

  const gradient = target.createLinearGradient(left, 0, right, 0);
  edges.forEach((x) => {
    const shown = shownAt(x, { cut, cameraX });
    gradient.addColorStop((x - left) / (right - left), `rgba(0, 0, 0, ${shown})`);
  });

  return gradient;
}

// a scene with a soft edge is drawn on its own and laid over the picture fading out across that
// edge, so two scenes cross-fade there, never trading pixels in a checker
export function drawFaded(context, { scratch, cut, cameraX, left, right }, draw) {
  // a picture kept on the CPU: on the GPU, Chrome laid a stale copy of it on the screen in a ride's
  // open sky (Koh Rong's hoist), its whole sky the shaft's dark
  const target = scratch.getContext('2d', { willReadFrequently: true });
  target.setTransform(1, 0, 0, 1, 0, 0);
  target.clearRect(0, 0, scratch.width, scratch.height);
  target.setTransform(context.getTransform());
  target.imageSmoothingEnabled = context.imageSmoothingEnabled;
  target.globalAlpha = context.globalAlpha;
  target.globalCompositeOperation = 'source-over';

  target.save();
  target.beginPath();
  target.rect(left, 0, right - left, VIEW_HEIGHT);
  target.clip();
  draw(target);
  target.restore();

  target.globalAlpha = 1;
  target.globalCompositeOperation = 'destination-in';
  target.fillStyle = fadeMask(target, { cut, cameraX, left, right });
  target.fillRect(left, 0, right - left, VIEW_HEIGHT);
  target.globalCompositeOperation = 'source-over';

  context.save();
  context.setTransform(1, 0, 0, 1, 0, 0);
  context.globalAlpha = 1;
  context.drawImage(scratch, 0, 0);
  context.restore();
}
