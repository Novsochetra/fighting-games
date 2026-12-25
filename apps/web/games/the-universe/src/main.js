import { createArcadeExit } from '../../../packages/host/src/arcade-exit.js';
import { Howl, Howler } from '../../../packages/howler/src/vendor/howler.js';
import { Game } from './view/game.js';
import { UI } from './ui.js';
import { Engine } from './sim/engine.js';
import { DEFAULTS } from './sim/universe.js';
import { homeStar } from './sim/galaxy.js';
import { installInput } from './input/install-input.js';
import { createLookAround } from './input/look-around.js';
import { createPlayer } from './sound/player.js';
import { readScene } from './sound/scene.js';
import { createSound } from './sound/sound.js';

function connect(receive) {
  return new Promise((done) => {
    let settled = false;
    const local = () => {
      if (settled) {
        return;
      }

      settled = true;
      const engine = new Engine(
        (m) => receive(m),
        (f) => setTimeout(f, 0),
      );
      done((m) => engine.handle(m));
    };
    try {
      const w = new Worker(new URL('./sim/worker.js', import.meta.url), { type: 'module' });
      w.onmessage = (e) => {
        if (e.data.type === 'ready') {
          if (!settled) {
            settled = true;
            done((m) => w.postMessage(m));
          }
        } else {
          receive(e.data);
        }
      };
      w.onerror = local;
      setTimeout(local, 6000);
    } catch {
      local();
    }
  });
}

function installExit() {
  const leave = createArcadeExit({ location, history, referrer: document.referrer });

  document.querySelectorAll('[data-leave]').forEach((link) => {
    link.addEventListener('click', (event) => {
      event.preventDefault();
      leave();
    });
  });
}

function startGame() {
  try {
    return new Game(document.getElementById('view'));
  } catch (error) {
    document.getElementById('startNote').textContent =
      'This game needs 3D graphics (WebGL 2), and this browser could not start it.';
    throw error;
  }
}

// a browser that blocks storage throws as soon as it is asked for
function openStorage() {
  try {
    return window.localStorage;
  } catch {
    return null;
  }
}

function installSound(ui) {
  const sound = createSound({ player: createPlayer({ Howl, Howler }), storage: openStorage() });
  ui.useSound(sound);

  document.addEventListener('visibilitychange', () => sound.away(document.hidden));
  document.addEventListener('click', ({ target }) => {
    if (target.closest('button, label.flip') && !target.closest('#start')) {
      sound.cue('press');
    }
  });
  document.addEventListener('input', ({ target }) => {
    if (target.type === 'range') {
      sound.cue('tick');
    }
  });

  return sound;
}

// a photo holds the world still, and only the view moves
function drawFrame({ game, ui, lookAround }, dt) {
  const { isOpen: isPhotoOpen } = ui.photo;
  const step = isPhotoOpen ? 0 : dt;

  ui.tick(step);
  lookAround(dt, isPhotoOpen);
  if (isPhotoOpen) {
    ui.photo.aim();
  }

  game.frame(step);
  ui.after(step);
  if (!isPhotoOpen) {
    game.tune(dt);
  }
}

function runFrames({ game, ui, sound }) {
  const lookAround = createLookAround(game);
  let last = performance.now();

  const frame = (now) => {
    const dt = Math.min(0.1, (now - last) / 1000);
    last = now;
    drawFrame({ game, ui, lookAround }, dt);
    if (!document.body.classList.contains('void')) {
      sound.hear(readScene(game, ui), dt);
    }

    requestAnimationFrame(frame);
  };

  requestAnimationFrame(frame);
}

async function boot() {
  installExit();

  const game = startGame();
  const home = { ...DEFAULTS };
  const state = { cfg: home, home, star: homeStar(home), changes: [], systems: {}, started: false };
  game.spot = { cfg: home, star: state.star };

  const screen = { ui: null };
  const send = await connect((message) => {
    if (message.type === 'born') {
      game.born(message);
    }

    if (message.type === 'view') {
      game.show(message);
    }

    screen.ui?.receive(message);
  });

  screen.ui = new UI(game, send, state);
  screen.ui.touch = installInput({
    window,
    layer: document.getElementById('touch'),
    view: document.getElementById('view'),
    ui: screen.ui,
    game,
  });
  send({ type: 'new', cfg: state.cfg, changes: state.changes });
  addEventListener('resize', () => {
    game.resize();
    screen.ui.photo.fit();
  });
  runFrames({ game, ui: screen.ui, sound: installSound(screen.ui) });
}

boot();
