import { VIEW_WIDTH } from '../../../src/config.js';
import { missionAt } from '../../../src/data/missions/index.js';
import { createMemory } from './autopilot/drive.js';
import { whenGameReady } from './game-frame.js';
import {
  countMarks,
  fillChoices,
  findControls,
  followMission,
  markZone,
  pickMission,
  showStuck,
} from './panel.js';
import { startMission } from './start-mission.js';
import { wireEditor } from './editor/wire-editor.js';
import { wireMarks } from './marks/wire-marks.js';
import { wireNotes } from './notes/wire-notes.js';
import { createTimeControl } from './time-control.js';
import { seekAlong, shownX } from './timeline/ride-preview.js';
import { zoneStartX } from './timeline/road.js';
import { wireTimeline } from './timeline/wire-timeline.js';
import { createTour, describe, restartTour, tourFrame } from './tour.js';
import { wireBar } from './wire-bar.js';

// a stuck spot is shown from a little before it, so the hero walks into it again
const GO_BEFORE = 120;

const controls = findControls(document);
const tour = createTour();
const iframe = document.getElementById('game');
const { handle, win } = await whenGameReady(iframe);
const { game } = handle;
const page = { doc: document, handle, game, frame: iframe };
const shown = { status: '', stuck: -1, zone: -1 };
const time = createTimeControl(win, { steer, onFrame });
const frame = win.document.getElementById('game');
const timeline = wireTimeline({ doc: document, game, frame, tour, seek });

function refreshPause() {
  controls.pause.textContent = time.paused ? 'Play' : 'Pause';
  controls.step.disabled = !time.paused;
}

function refreshPanel() {
  const status = describe(tour, game);
  if (status !== shown.status) {
    controls.status.textContent = status;
    shown.status = status;
  }

  if (game.stage.zoneIndex !== shown.zone) {
    markZone(controls, game.mode === 'play' ? game.stage.zoneIndex : -1);
    shown.zone = game.stage.zoneIndex;
  }

  if (tour.stuck.length !== shown.stuck) {
    showStuck(controls, tour.stuck, goTo);
    shown.stuck = tour.stuck.length;
  }
}

// while editing the autopilot lets the hero be, as nothing ticks to move him on
function steer() {
  if (!editor.editing() && tourFrame(tour, game)) {
    time.paused = true;
    refreshPause();
  }
}

function onFrame() {
  refreshPanel();
  timeline.onFrame();
  editor.onFrame();
  marks.onFrame();
}

function start() {
  const index = Number(controls.mission.value);
  restartTour(tour, index);
  startMission(handle, index, controls.hero.value);

  shown.zone = -1;
  time.paused = false;
  refreshPause();
}

function ensureStarted() {
  const picked = Number(controls.mission.value);
  const isOn = tour.mission === picked && game.missionIndex === picked && game.mode === 'play';
  if (!isOn) {
    start();
  }

  return !isOn;
}

// a seek while paused runs one tick, so the game draws the spot it moved to; while editing it
// only looks there
function seek(x) {
  if (editor.editing()) {
    editor.lookAlong(x);
    return;
  }

  ensureStarted();
  seekAlong(game, missionAt(game.missionIndex), x);
  Object.assign(tour, { memory: createMemory(), ended: false });

  if (time.paused) {
    time.steps = 1;
  }
}

function pickZone(zoneIndex) {
  seek(zoneStartX(missionAt(Number(controls.mission.value)), zoneIndex));
}

function goTo(spot) {
  pickMission(controls, spot.mission);
  seek(spot.x - GO_BEFORE);
}

function togglePause() {
  time.paused = !time.paused;
  refreshPause();
}

function tourKey(event) {
  if (event.key === 'p' || event.key === 'P') {
    togglePause();
  } else if (event.key === '.') {
    time.steps += 1;
  } else if ((event.key === 'ArrowLeft' || event.key === 'ArrowRight') && tour.mission !== null) {
    const from = shownX(game, missionAt(game.missionIndex));
    seek(from + (event.key === 'ArrowLeft' ? -VIEW_WIDTH : VIEW_WIDTH));
  }
}

// these keys work while the page around the game has the focus; in the game they play it
document.addEventListener('keydown', (event) => {
  if (notes.onKey(event) || (!notes.isOpen() && editor.onKey(event))) {
    event.preventDefault();
  } else if (!notes.isOpen() && marks.onKey(event)) {
    event.preventDefault();
  } else if (!notes.isOpen() && !event.target.matches?.('select, input, textarea')) {
    tourKey(event);
  }
});

fillChoices(controls, game.settings.hero);
followMission(controls, pickZone);
wireBar({
  ...{ controls, time, game, tour, start, togglePause },
  ...{ doc: document, win, more: document.querySelector('[data-more]') },
});
controls.mission.addEventListener('change', () => (shown.zone = -1));
refreshPause();
Object.assign(controls.start, { disabled: false, textContent: 'Start' });
const editor = wireEditor({ ...page, tour: { tour, time, controls, start, refreshPause } });
const notes = wireNotes({
  ...page,
  tour: { time, refreshPause },
  piecesIn: editor.piecesIn,
  mark: (note, words) => marks.circleNote(note, words),
});
const marks = wireMarks({
  ...page,
  tour: { time, controls, refreshPause, ensureStarted },
  onCounts: (counts) => countMarks(controls, counts),
});

// after a click on the game its own window has the keys, and N is not one the game plays with
win.addEventListener('keydown', (event) => {
  if (notes.onKey(event)) {
    event.preventDefault();
  }
});

// browser checks read the tour's clock and steering through this handle
window.__tour = { tour, time, game };
