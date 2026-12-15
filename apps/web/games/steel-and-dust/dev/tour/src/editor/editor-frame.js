import { MISSIONS } from '../../../../src/data/missions/index.js';
import { holdWhenShown } from './edit-mode.js';
import { currentSpec, missionOf, pickedTag, rebuildThings } from './editor.js';
import { editedKeys } from './edited.js';
import { drawOverlay } from './overlay-draw.js';
import { gameBox } from './screen-map.js';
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

function refind(context) {
  const { editor, session } = context;
  const mission = missionOf(editor);
  const moved = mission !== context.shownMission;
  if (moved || editor.stale || ++context.frames % REFIND_FRAMES === 0) {
    editor.picked = moved ? null : editor.picked;
    context.shownMission = mission;
    rebuildThings(editor);
    context.edited = editedKeys(session.originals[mission], currentSpec(editor));
  }

  return mission;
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
