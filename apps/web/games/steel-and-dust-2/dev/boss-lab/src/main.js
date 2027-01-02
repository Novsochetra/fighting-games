import { createGameView } from '../../../src/boot/game-view.js';
import { RENDER_SCALE, VIEW_HEIGHT, VIEW_WIDTH } from '../../../src/config.js';
import { ACTS, saveWords } from './acts.js';
import { wireKeys } from './keys.js';
import { pickScene } from './pick-scene.js';
import { createPlayer } from './player.js';
import { SIEGE_BRUTE_LAB } from './scenes/siege-brute/index.js';
import { createStates } from './scene-states.js';
import { goTo, playOn } from './show-frame.js';
import { createSounds } from './sounds.js';
import { findParts, readColors } from './view/find-parts.js';
import { wireNote } from './view/note.js';
import { refreshPage } from './view/refresh-page.js';
import { buildList } from './view/scene-list.js';
import { wireScreen } from './view/wire-screen.js';

// the game's folder, where its pictures are, from this page
const GAME = '../../';
const SCREEN = { width: VIEW_WIDTH * RENDER_SCALE, height: VIEW_HEIGHT * RENDER_SCALE };

function createLab(doc) {
  const canvas = Object.assign(doc.createElement('canvas'), SCREEN);
  const view = createGameView({ window: doc.defaultView, canvas, baseUrl: GAME });
  const fight = { ...SIEGE_BRUTE_LAB, view };
  const scenes = fight.groups.flatMap((group) => group.scenes);
  const lab = {
    ...{ doc, fight, scenes, parts: findParts(doc), colors: readColors(doc) },
    ...{ states: createStates(doc.defaultView.localStorage), sounds: createSounds() },
    ...{ scene: scenes[0], frames: [], at: 0, turn: 0, status: '' },
    ...{ zoom: 1, center: null, isBoxed: false, isSheet: false, isNoting: false },
  };
  lab.player = createPlayer(doc.defaultView, {
    next: (steps) => playOn(lab, steps),
    onStop: () => refreshPage(lab),
  });

  return lab;
}

function wirePage(lab) {
  const { parts, fight } = lab;
  parts.boss.textContent = fight.name;
  buildList(parts, fight.groups, (scene) => pickScene(lab, scene));
  parts.slide.addEventListener('input', () => goTo(lab, Number(parts.slide.value)));
  parts.buttons.addEventListener('click', (event) => ACTS[event.target.dataset.do]?.(lab));
  wireNote(parts, (words) => saveWords(lab, words));
  wireScreen(lab);
  wireKeys(lab);
}

function sceneNamed(lab) {
  const [id, frame] = lab.doc.location.hash.slice(1).split('/');
  const scene = lab.scenes.find((one) => one.id === id) ?? lab.scenes[0];

  return { scene, at: (Number(frame) || 1) - 1 };
}

const lab = createLab(document);
wirePage(lab);

// browser checks go from scene to scene through this handle
window.__bossLab = { lab, pickScene };

const openNamed = () => {
  const { scene, at } = sceneNamed(lab);

  return pickScene(lab, scene, at);
};

// a link of a note put in a lab that is already open
window.addEventListener('hashchange', openNamed);

await openNamed();
