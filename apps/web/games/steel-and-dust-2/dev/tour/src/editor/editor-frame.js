import { MISSIONS } from '../../../../src/data/missions/index.js';
import { holdAgainOnStart, holdWhenShown } from './edit-mode.js';
import { currentSpec, missionOf, notify, pickedTag, rebuildThings } from './editor.js';
import { editedKeys } from './edited.js';
import { drawOverlay } from './overlay-draw.js';
import { gameBox } from './screen-map.js';
import { valueAt } from './spec-ops.js';
import { drawTimelineMarks } from './timeline-marks.js';

// the things are found again now and then while editing, as pictures still loading come in
const REFIND_FRAMES = 20;

function sizeOverlay(overlay) {
  const scale = overlay.ownerDocument.defaultView.devicePixelRatio || 1;
  const width = Math.round(overlay.clientWidth * scale);
  const height = Math.round(overlay.clientHeight * scale);
  if (overlay.width !== width || overlay.height !== height) {
    Object.assign(overlay, { width, height });
  }

  return scale;
}

export function geometryOf({ overlay, frame }) {
  return gameBox(overlay, frame, frame.contentDocument?.getElementById('game') ?? frame);
}

// a painted layer drifts with the camera, so the things are found again as the view moves
function refind(context) {
  const { editor, session } = context;
  const mission = missionOf(editor);
  const cameraX = editor.live.game.camera.x;
  const moved = mission !== context.shownMission;
  const looked = cameraX !== context.shownCamera;
  if (moved || looked || editor.stale || ++context.frames % REFIND_FRAMES === 0) {
    editor.picked = moved ? null : editor.picked;
    Object.assign(context, { shownMission: mission, shownCamera: cameraX });
    rebuildThings(editor);
    if (moved) {
      notify(editor);
    }

    context.edited = editedKeys(session.originals[mission], currentSpec(editor));
    editedLayers(editor, session).forEach((key) => context.edited.add(key));
  }

  return mission;
}

function editedLayers(editor, session) {
  return editor.things
    .filter(({ ref }) => ref.at)
    .filter(
      ({ ref, entry }) =>
        JSON.stringify(valueAt(session.originals[ref.doc], ref.at)) !== JSON.stringify(entry),
    )
    .map(({ key }) => key);
}

export function drawEditorFrame(context) {
  const { editor, overlay, live, marks } = context;
  if (!editor.editing) {
    drawTimelineMarks(marks, { editing: false });
    return;
  }

  // the tour holds the road still while editing, so the game's own pause (a hidden tab) is let go of
  if (live.game.mode === 'pause') {
    live.handle.act('resume');
  }

  holdAgainOnStart(context);
  holdWhenShown(context);

  const scale = sizeOverlay(overlay);
  const paint = overlay.getContext('2d');
  paint.setTransform(scale, 0, 0, scale, 0, 0);
  paint.clearRect(0, 0, overlay.width, overlay.height);
  if (context.holding) {
    return;
  }

  const mission = refind(context);
  const scene = {
    box: geometryOf(context),
    cameraX: live.game.camera.x,
    zones: MISSIONS[mission].zones,
    things: editor.things,
    hover: editor.hover,
    picked: pickedTag(editor),
    edited: context.edited,
    outlines: editor.outlines,
    colors: context.colors,
  };

  drawOverlay(paint, scene);
  drawTimelineMarks(marks, {
    ...scene,
    editing: true,
    length: MISSIONS[mission].length,
    picked: editor.picked?.key,
  });
}
