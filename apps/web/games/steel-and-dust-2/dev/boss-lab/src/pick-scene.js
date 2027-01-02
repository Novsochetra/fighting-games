import { recordScene } from './record/record-scene.js';
import { showStrip } from './record/show-strip.js';
import { goTo, showFrame } from './show-frame.js';
import { refreshPage } from './view/refresh-page.js';
import { showMarks } from './view/timeline.js';

function framesOf(lab, scene, isOff) {
  if (scene.strip) {
    return showStrip(lab.doc, { ...scene.strip, colors: lab.colors });
  }

  const onFrames = (frames) => {
    if (!isOff()) {
      const status = `The game plays it: ${frames.length} of ${scene.ticks}`;
      Object.assign(lab, { frames, at: frames.length - 1, status });
      showFrame(lab);
    }
  };

  return recordScene(lab.fight, scene, { isOff, onFrames });
}

function markSlide(lab, frames) {
  const onGo = (at) => goTo(lab, at);
  showMarks(lab.parts, { frames, length: frames.length, onGo });
}

// a scene is played once by the real game and its frames are kept; `at` is the one to open on
export async function pickScene(lab, scene, at = 0) {
  lab.player.clock.isOn = false;
  const turn = ++lab.turn;
  const isOff = () => lab.turn !== turn;
  Object.assign(lab, { scene, frames: [], at: 0, center: null, isSheet: false, status: '' });
  markSlide(lab, []);
  refreshPage(lab);

  try {
    const frames = await framesOf(lab, scene, isOff);
    if (!isOff()) {
      Object.assign(lab, { frames, status: '' });
      markSlide(lab, frames);
      await goTo(lab, at);
    }
  } catch (error) {
    lab.status = `This scene did not play: ${error.message}`;
    refreshPage(lab);
    throw error;
  }
}

export function pickNext(lab, way) {
  const { scenes } = lab;
  const next = (scenes.indexOf(lab.scene) + way + scenes.length) % scenes.length;

  return pickScene(lab, scenes[next]);
}
