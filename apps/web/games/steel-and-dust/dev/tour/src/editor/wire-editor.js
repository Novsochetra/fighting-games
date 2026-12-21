import { VIEW_WIDTH } from '../../../../src/config.js';
import { PAINTED_BACKDROPS } from '../../../../src/data/backdrops/index.js';
import { MISSION_SPECS } from '../../../../src/data/missions/index.js';
import { createActions } from './editor-actions.js';
import { drawEditorFrame, geometryOf } from './editor-frame.js';
import { editorKey } from './editor-keys.js';
import { findPanel, renderPanel } from './editor-panel.js';
import { keep, restore, save } from './editor-persist.js';
import { createEditor, notify, specFor, zoneLabels } from './editor.js';
import { changedDocs, createEditSession } from './edit-session.js';
import { installPanel } from './install-panel.js';
import { lookAt } from './live-mission.js';
import { readColors } from './overlay-draw.js';
import { piecesIn } from './pieces-in.js';
import { installPointer } from './pointer.js';
import { createTimelineMarks } from './timeline-marks.js';

function stateOf({ editor, session }) {
  return {
    editing: editor.editing,
    spec: editor.picked ? specFor(editor, editor.picked.ref.doc) : null,
    ref: editor.picked?.ref ?? null,
    zoneLabels: zoneLabels(editor),
    steps: session.steps,
    undone: session.undone.length,
    docs: changedDocs(session).length,
  };
}

// the scene editor of the tour: `tour` is what main.js hands it of the tour (its time, controls,
// start and pause), and it gives back what main.js calls on each frame, key and seek
export function wireEditor({ doc, handle, game, frame, tour }) {
  // the missions by their index and the painted backdrops by their theme's name
  const session = createEditSession({ ...MISSION_SPECS, ...PAINTED_BACKDROPS });
  const live = { handle, game };
  const editor = createEditor({ doc, live, session });

  const overlay = doc.querySelector('[data-edit-overlay]');
  const context = {
    ...tour,
    ...{ editor, session, live, overlay, frame },
    win: doc.defaultView,
    panel: findPanel(doc),
    marks: createTimelineMarks(doc),
    colors: readColors(doc),
    frames: 0,
    edited: new Set(),
    shownMission: -1,
  };

  context.save = () => save(context);
  context.pointer = installPointer({ editor, overlay, geometry: () => geometryOf(context) });

  const actions = createActions(context);
  installPanel(context, actions);

  editor.listeners.add(() => {
    renderPanel(context.panel, stateOf(context));
    keep(context);
  });

  restore(context);
  notify(editor);

  return {
    editing: () => editor.editing,
    onFrame: () => drawEditorFrame(context),
    onKey: (event) => editorKey(event, { editing: editor.editing, picked: editor.picked, actions }),
    piecesIn: (area) => piecesIn(editor, area),
    lookAlong: (x) => lookAt(live, x - VIEW_WIDTH / 2),
  };
}
