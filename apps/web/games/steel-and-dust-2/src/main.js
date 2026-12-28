import { bootLoading } from './boot/boot-loading.js';
import { createClock, ticksDue } from './boot/fixed-step.js';
import { openRoad } from './boot/open-road.js';
import { createSession } from './boot/create-session.js';
import { findElements } from './boot/dom-elements.js';
import { createGameView } from './boot/game-view.js';
import { installInput } from './boot/install-input.js';
import { installUi } from './boot/install-ui.js';
import { installPadScreen } from './pad/pad-screen.js';
import { isPadMode, startPadMode } from './pad/pad-mode.js';
import { TICK_MS } from './config.js';
import { MISSIONS } from './data/missions/index.js';
import { drawChangedFrame } from './render/draw-changed-frame.js';
import { isToldRoundHim } from './render/hud/clear-layout.js';
import { missionWait, sceneLoaded } from './render/scene-loaded.js';
import { canAffordHeavy, ultReady } from './sim/combat/ult-bar.js';
import { isFightOver } from './sim/stage/loot-time.js';
import { beginTick, runTick } from './sim/tick.js';
import { createPadGivesWay } from './ui/screen/pad-gives-way.js';
import { installTitleScene } from './ui/screen/title-scene.js';

openRoad(window.location);
const elements = findElements(document);
const { game, audio, ui, online, phones, seats } = createSession({ window });
const padMode = startPadMode({ window, game });
const pad = { connected: false };
const { layout, fullscreen, menus, act, supporters, demoStage } = installUi({
  window,
  elements,
  game,
  audio,
  ui,
  pad,
  online,
  phones,
  seats,
});
const { touchPad, gamepad } = installInput({
  window,
  elements,
  game,
  audio,
  ui,
  layout,
  menus,
  phones,
  padMode,
  seats,
});
layout.onFit = () => touchPad.restStick();
if (padMode) {
  installPadScreen({ document, padMode, act });
}

const titleScene = installTitleScene(window);
const givePadWay = createPadGivesWay({ elements, game });
let view = null;
let clock = null;

function syncDom() {
  if (menus.sync()) {
    const live = game.mode === 'play' || game.mode === 'pad';
    elements.touch.classList.toggle('live', live);
    if (live) {
      touchPad.restStick();
    }
  }

  elements.touch.classList.toggle('aside', isToldRoundHim(game));
  givePadWay();
  supporters.followRun(game);
  const playing = game.mode === 'play';
  // a skin may have no such button, and the pad is drawn again when the skin changes
  touchPad
    .control('ult')
    ?.classList.toggle('ready', ultReady(game) && playing && !isFightOver(game));
  touchPad.control('heavy')?.classList.toggle('empty', !canAffordHeavy(game) && playing);
}

// a frame that runs several ticks offsets each tick's sounds, so they keep their spacing
function runTicks(count) {
  for (let i = 0; i < count; i++) {
    audio.setTickOffset((i * TICK_MS) / 1000);
    beginTick(game);
    gamepad.poll();
    pad.connected = gamepad.state.connected;
    runTick(game);
    audio.update();
  }

  audio.setTickOffset(0);
}

// the menus' painting is opaque, so the game screen under it is not drawn at all; drawing it there
// kept the phone's GPU busy for nothing on the title and the hero select. A phone that is another
// game's pad shows no fight at all, and a demo in How to play is a fight of its own to draw
function screenCovered() {
  return elements.menus.dataset.scene === 'on' || isPadMode(game) || demoStage.isOn();
}

// nothing moves behind the loading screen; the clock still keeps time there, so play does not
// rush to catch up once the road and the Shade are in
function frame(now) {
  const due = ticksDue(clock, now, TICK_MS);
  if (sceneLoaded(view, game) && !isPadMode(game)) {
    runTicks(due);
  }

  // the menus follow this frame's ticks first, so the frame play starts on is drawn
  syncDom();
  if (!screenCovered()) {
    drawChangedFrame(game, view);
  }

  demoStage.frame(due, view);
  bootLoading.loader.update(now, missionWait(view, game));
  titleScene.frame(now);
  requestAnimationFrame(frame);
}

layout.applyTouchSettings();
fullscreen.refreshLabels();
syncDom();
// the fighters, raiders and effects (about 8 MB) wait for the menu art, so the title comes up first
bootLoading.spritesMayStart.then(() => {
  view = createGameView({ window, canvas: elements.canvas });
  clock = createClock(performance.now());
  bootLoading.appReady();
  // the supporters the credits name wait until the game is up, so they never hold its loading
  supporters.load();
  requestAnimationFrame(frame);
});

// browser checks and automated tests drive the game through this handle
window.__steelAndDust = {
  game,
  act,
  audio: audio.debugState,
  menus: () => menus.state.stack.slice(),
  gamepad,
  // the map tour's editor reads the art drawn and lays edited missions into the list played
  view: () => view,
  missions: MISSIONS,
};
