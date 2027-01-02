import { clamp } from '../../../src/lib/math.js';
import { SPEEDS } from './player.js';
import { refreshPage } from './view/refresh-page.js';
import { drawScreen, partShown } from './view/draw-screen.js';
import { tellFrame } from './view/tell-frame.js';

// what is on the screen now; a later call while the picture is unpacked wins
export async function showFrame(lab) {
  const { scene, at, frames } = lab;
  const frame = frames[at];
  const image = frame && (await createImageBitmap(await frame.picture));
  if (!image || lab.scene !== scene || lab.at !== at) {
    return;
  }

  drawScreen(lab.parts.screen, {
    image,
    boxes: lab.isBoxed ? frame.boxes : [],
    part: partShown({ zoom: lab.zoom, center: lab.center ?? frame.focus }),
    colors: lab.colors.boxes,
  });
  lab.parts.tell.textContent = tellFrame(frame);
  refreshPage(lab);
}

export function goTo(lab, at) {
  lab.player.clock.isOn = false;
  lab.at = clamp(at, 0, Math.max(0, lab.frames.length - 1));
  lab.isSheet = false;

  return showFrame(lab);
}

// slower than half the sounds would only stutter
export async function playOn(lab, steps) {
  const last = lab.frames.length - 1;
  const from = lab.at;
  lab.at = Math.min(last, from + steps);
  if (lab.player.clock.speed >= SPEEDS[1]) {
    lab.frames.slice(from + 1, lab.at + 1).forEach(({ sounds }) => lab.sounds.play(sounds));
  }

  await showFrame(lab);

  return lab.at < last;
}
