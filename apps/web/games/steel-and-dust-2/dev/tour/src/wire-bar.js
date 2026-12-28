import { knockOutFoes } from './autopilot/foes.js';
import { letGo } from './autopilot/drive.js';

function wireButtons({ controls, time, game, start, togglePause }) {
  controls.start.addEventListener('click', start);
  controls.pause.addEventListener('click', togglePause);
  controls.step.addEventListener('click', () => (time.steps += 1));
  controls.skip.addEventListener('click', () => knockOutFoes(game));
  controls.speed.addEventListener('change', () => (time.speed = Number(controls.speed.value)));
}

function wireToggles({ controls, tour, game }) {
  controls.autopilot.addEventListener('change', () => {
    tour.autopilot = controls.autopilot.checked;
    letGo(game);
  });
  controls.quick.addEventListener('change', () => (tour.quickFights = controls.quick.checked));
  controls.stop.addEventListener('change', () => (tour.stopAtEnd = controls.stop.checked));
}

function wireMenu({ more, doc, win }) {
  const close = () => (more.open = false);
  doc.addEventListener('pointerdown', (event) => {
    if (!more.contains(event.target)) {
      close();
    }
  });

  // a click in the game's frame stays in its own window
  win.addEventListener('pointerdown', close);

  more.addEventListener('keydown', (event) => {
    if (event.key === 'Escape') {
      close();
      more.querySelector('summary').focus();
    }
  });
}

export function wireBar(bar) {
  wireButtons(bar);
  wireToggles(bar);
  wireMenu(bar);
}
