import { VIEW_WIDTH } from '../../config.js';
import { boxOnStretch, stoneCopy } from './stone-pixels.js';
import { lampBox, litPixels } from './stone-glow.js';
import { shadePixels } from './stone-shade.js';

// light and shade that lie on the laid stone alone (a zone's `lights` of the kinds `shade` and
// `lamp`): never on the air between, nor on what lives, burns or can be broken in front of it
const lightsOf = ({ zone }, kind) => (zone.lights ?? []).filter((light) => light.kind === kind);

const colorOf = ({ color }, shade) => shade.kits?.[color] ?? shade.color;

function layShade(context, light, { stretch, createCanvas, shade, height }) {
  const box = boxOnStretch(light, { stretch, height });
  if (!box) {
    return;
  }

  const left = box.x + stretch.from;
  const copy = stoneCopy(context.canvas, { createCanvas, box });
  const color = colorOf(light, shade);
  shadePixels(copy.pixels, { shade: light, color, left, top: box.y });
  copy.context.putImageData(copy.pixels, 0, 0);

  context.drawImage(copy.canvas, left, box.y);
}

// the shades on the back walls alone (`onWall`) are laid before the ground is, all others after it;
// each takes its pixels back from the picture, so each is a step of its own
export function* shadeSteps(context, { walls = false, ...laying }) {
  const shades = lightsOf(laying.stretch, 'shade').filter(
    (light) => Boolean(light.onWall) === walls,
  );

  for (const light of shades) {
    layShade(context, light, laying);
    yield;
  }
}

function* glowOf(context, lamp, { stretch, createCanvas, shade, height }) {
  const box = boxOnStretch(lampBox(lamp), { stretch, height });
  if (!box) {
    return [];
  }

  const left = box.x + stretch.from;
  const { canvas, context: glow, pixels } = stoneCopy(context.canvas, { createCanvas, box });
  yield;

  const color = colorOf(lamp, shade);
  pixels.data.set(litPixels(pixels, { lamp, color, left, top: box.y }));
  glow.putImageData(pixels, 0, 0);
  yield;

  return [{ canvas, left, top: box.y, strength: lamp.strength }];
}

// a lamp flickers, so its light on the stone round it is a picture of its own
export function* glowSteps(context, laying) {
  const glows = [];
  for (const lamp of lightsOf(laying.stretch, 'lamp')) {
    glows.push(...(yield* glowOf(context, lamp, laying)));
  }

  return glows;
}

// a shaken screen shows this far past its own sides, and no further
const REACH = 64;

const isInView = (left, width, cameraX) =>
  left < cameraX + VIEW_WIDTH + REACH && left + width + REACH > cameraX;

const FLICKER = 0.16;

export function drawLampGlows(context, { glows, tick, cameraX }) {
  if (!glows.length) {
    return;
  }

  glows.forEach(({ canvas, left, top, strength }, i) => {
    if (!isInView(left, canvas.width, cameraX)) {
      return;
    }

    const wave = Math.sin(tick * 0.09 + i * 2.1) * 0.6 + Math.sin(tick * 0.23 + i) * 0.4;
    context.globalAlpha = strength * (1 - FLICKER / 2 + (FLICKER / 2) * wave);
    context.drawImage(canvas, left, top);
  });

  context.globalAlpha = 1;
}
