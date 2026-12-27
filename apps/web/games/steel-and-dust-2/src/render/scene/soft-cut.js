import { VIEW_HEIGHT } from '../../config.js';
import { clamp } from '../../lib/math.js';
import { grainMask } from './grain-mask.js';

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

export const softEdges = (cut) =>
  [
    { line: cut.from, width: cut.blendFrom ?? 0, keep: 'after' },
    { line: cut.to, width: cut.blendTo ?? 0, keep: 'before' },
  ].filter(({ width, line }) => width > 0 && Number.isFinite(line));

export function shownAt(x, { cut, cameraX }) {
  const blendFrom = cut.blendFrom ?? 0;
  const blendTo = cut.blendTo ?? 0;
  const coming = blendFrom ? (x - (cut.from - cameraX - blendFrom / 2)) / blendFrom : 1;
  const going = blendTo ? (cut.to - cameraX + blendTo / 2 - x) / blendTo : 1;

  return clamp(Math.min(coming, going), 0, 1);
}

const fades = new Map();

// how much of the scene is gone in each column of a band `width` wide. A gradient over the whole of a picture kept on the
// CPU took ten times as long as all the rest of a frame; a strip laid over the band alone takes next to nothing
function fadeStrip(page, { width, keep }) {
  const key = `${width}-${keep}`;
  if (!fades.has(key)) {
    const strip = Object.assign(page.createElement('canvas'), { width, height: 1 });
    const context = strip.getContext('2d');
    for (let x = 0; x < width; x++) {
      const come = (x + 0.5) / width;
      context.globalAlpha = keep === 'after' ? 1 - come : come;
      context.fillRect(x, 0, 1, 1);
    }

    fades.set(key, strip);
  }

  return fades.get(key);
}

// in a `grain` each pixel of the band is one scene's or the other's: a sky at half strength is no sky
function takeOut(target, { cut, cameraX, page }) {
  target.globalCompositeOperation = 'destination-out';
  for (const { line, width, keep } of softEdges(cut)) {
    const left = line - width / 2 - cameraX;
    if (cut.grain) {
      target.drawImage(grainMask(page, { width, keep }), Math.round(left), 0);
    } else {
      target.drawImage(fadeStrip(page, { width, keep }), left, 0, width, VIEW_HEIGHT);
    }
  }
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
  takeOut(target, { cut, cameraX, page: context.canvas.ownerDocument });
  target.globalCompositeOperation = 'source-over';

  context.save();
  context.setTransform(1, 0, 0, 1, 0, 0);
  context.globalAlpha = 1;
  context.drawImage(scratch, 0, 0);
  context.restore();
}
