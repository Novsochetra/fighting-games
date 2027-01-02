import { pickNext } from './pick-scene.js';
import { SPEEDS } from './player.js';
import { goTo, showFrame } from './show-frame.js';
import { showAllFrames } from './view/all-frames.js';
import { noteOf, saveNote } from './view/note.js';
import { refreshPage } from './view/refresh-page.js';
import { tellFrame } from './view/tell-frame.js';

const ZOOMS = [1, 2, 3, 4];
// a strip of few pictures shows them all, a long scene every fourth
const EVERY = 4;
const FEW = 30;

const after = (list, one) => list[(list.indexOf(one) + 1) % list.length];

async function play(lab) {
  const { player, frames } = lab;
  lab.sounds.allow();
  if (player.clock.isOn) {
    player.stop();
    return;
  }

  if (lab.at >= frames.length - 1) {
    await goTo(lab, 0);
  }

  lab.isSheet = false;
  player.start();
  refreshPage(lab);
}

function speed(lab) {
  const { clock } = lab.player;
  clock.speed = after(SPEEDS, clock.speed);
  refreshPage(lab);
}

function zoom(lab) {
  Object.assign(lab, { zoom: after(ZOOMS, lab.zoom), center: null });

  return showFrame(lab);
}

function boxes(lab) {
  lab.isBoxed = !lab.isBoxed;

  return showFrame(lab);
}

async function sheet(lab) {
  lab.player.clock.isOn = false;
  lab.isSheet = !lab.isSheet;
  refreshPage(lab);
  if (lab.isSheet) {
    const every = lab.frames.length > FEW ? EVERY : 1;
    const onGo = (at) => goTo(lab, at);
    await showAllFrames(lab.parts, { frames: lab.frames, every, onGo });
  }
}

function good(lab) {
  const { states, scene } = lab;
  states.set(scene.id, states.of(scene.id) === 'good' ? '' : 'good');
  refreshPage(lab);
}

function note(lab) {
  lab.player.clock.isOn = false;
  lab.isNoting = !lab.isNoting;
  refreshPage(lab);
  if (lab.isNoting) {
    lab.parts.words.focus();
  }
}

export const ACTS = {
  ...{ play, speed, zoom, boxes, sheet, good, note },
  back: (lab) => goTo(lab, lab.at - 1),
  ahead: (lab) => goTo(lab, lab.at + 1),
  up: (lab) => pickNext(lab, -1),
  down: (lab) => pickNext(lab, 1),
};

export async function saveWords(lab, words) {
  const { scene, at, frames, doc } = lab;
  if (!words) {
    return;
  }

  const told = tellFrame(frames[at]);
  const address = doc.location.href;
  const written = noteOf({ words, boss: lab.fight.name, scene, at, told, address });
  const result = await saveNote(doc.defaultView, written, lab.parts.screen);
  lab.status = result.words;
  if (result.saved) {
    lab.states.set(scene.id, 'note');
    lab.parts.words.value = '';
    lab.isNoting = false;
  }

  refreshPage(lab);
}
