import { isTyping } from '../editor/editor-keys.js';
import { checkZone, followCheck } from './check-zone.js';
import { readMarkColors } from './draw-marks.js';
import { arrive } from './go-to-mark.js';
import { NOTHING, circleNote, loadMarks, pickMark, setMarkState, stepMark } from './marks-acts.js';
import { createMarksClient } from './marks-client.js';
import { findMarksPanel, showMarksStatus } from './marks-panel.js';
import { draw, follow, pickedMission, zoneInView } from './marks-view.js';

const STEPS = { ArrowDown: 1, ArrowUp: -1 };

function toggleShown(context) {
  context.isShown = !context.isShown;
  context.panel.show.setAttribute('aria-pressed', String(context.isShown));
}

function onKey(context, event) {
  if (isTyping(event) || event.metaKey || event.ctrlKey || event.altKey) {
    return false;
  }

  if (event.key === 'm' || event.key === 'M') {
    toggleShown(context);
    return true;
  }

  if (STEPS[event.key] && context.numbered.length) {
    stepMark(context, STEPS[event.key]);
    return true;
  }

  return false;
}

function wireButtons(context) {
  const { panel } = context;
  panel.show.addEventListener('click', () => toggleShown(context));
  panel.check.addEventListener('click', () => {
    checkZone(context, { scene: pickedMission(context).theme, zone: context.zone });
  });
}

function takeMission(context) {
  Object.assign(context, NOTHING, { going: null, zone: '0', inView: zoneInView(context) });
  showMarksStatus(context.panel, '');
  context.reload();
}

export function wireMarks({ doc, handle, game, frame, tour, onCounts }) {
  const context = {
    ...NOTHING,
    ...{ handle, game, frame, onCounts, ...tour },
    panel: findMarksPanel(doc),
    colors: readMarkColors(doc),
    client: createMarksClient((...request) => doc.defaultView.fetch(...request)),
    isShown: true,
    zone: '0',
    inView: '0',
  };
  const reload = () => loadMarks(context);
  Object.assign(context, {
    reload,
    acts: {
      onPick: (id) => pickMark(context, id),
      onState: (id, state) => setMarkState(context, id, state),
    },
  });

  wireButtons(context);
  tour.controls.mission.addEventListener('change', () => takeMission(context));

  reload();
  followCheck(context);

  return {
    onKey: (event) => onKey(context, event),
    circleNote: (note, words) => circleNote(context, note, words),

    onFrame: () => {
      arrive(context);
      follow(context);
      draw(context);
    },
  };
}
