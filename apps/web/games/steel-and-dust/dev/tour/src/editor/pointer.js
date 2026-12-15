import { commitEdit, pickThing, showDrag, specFor, under } from './editor.js';
import { nextPick } from './hit-test.js';
import { lookAt } from './live-mission.js';
import { copyOps, canCopy, moveOps } from './moves.js';
import { pointIn, toWorld } from './screen-map.js';

// a press moves nothing until the pointer has gone this far, so a click never nudges what it picks
const START_DRAG = 3;
const SAME_SPOT = 3;

// the right or middle button drags the view along the road, whatever is under it, as painted
// layers cover most of the screen
const PAN_BUTTONS = new Set([1, 2]);

const apart = (first, second) => Math.hypot(first.x - second.x, first.y - second.y);

function press(context, event) {
  const { editor, overlay, geometry } = context;
  const at = pointIn(overlay, event);
  const box = geometry();
  const { camera } = editor.live.game;
  const hits = PAN_BUTTONS.has(event.button) ? [] : under(editor, toWorld(box, camera.x, at));
  if (!hits.length) {
    pickThing(editor, PAN_BUTTONS.has(event.button) ? editor.picked : null);

    return { kind: 'pan', from: at, box, cameraX: camera.x };
  }

  // the thing already picked stays picked when pressed again, even under another, so it can be dragged
  const held = hits.find((found) => found.key === editor.picked?.key);
  pickThing(editor, held ?? hits[0]);

  return {
    kind: 'move',
    from: at,
    box,
    hits,
    wasPicked: Boolean(held),
    ref: editor.picked.ref,
    base: specFor(editor, editor.picked.ref.doc),
    copy: event.altKey && canCopy(editor.picked.ref),
    moving: false,
    ops: [],
  };
}

function drag(context, gesture, event) {
  const at = pointIn(context.overlay, event);
  if (gesture.kind === 'pan') {
    lookAt(context.editor.live, gesture.cameraX - (at.x - gesture.from.x) / gesture.box.scale);
    return;
  }

  if (!gesture.moving && apart(at, gesture.from) < START_DRAG) {
    return;
  }

  gesture.moving = true;
  const dx = Math.round((at.x - gesture.from.x) / gesture.box.scale);
  const dy = event.shiftKey ? 0 : Math.round((at.y - gesture.from.y) / gesture.box.scale);
  const make = gesture.copy ? copyOps : moveOps;
  gesture.ops = make(gesture.base, gesture.ref, { dx, dy });
  showDrag(context.editor, gesture.ops, gesture.ref.doc);
}

// a click on the spot of the last one, on what is picked, picks the next thing down there
function release(context, gesture, at) {
  const { editor } = context;
  if (gesture.kind === 'move' && gesture.moving) {
    const pick = gesture.copy ? { ...gesture.ref, index: gesture.ref.index + 1 } : gesture.ref;
    commitEdit(editor, gesture.ops, { doc: gesture.ref.doc, pick });
  } else if (gesture.kind === 'move' && gesture.wasPicked && context.lastClick) {
    const again = apart(at, context.lastClick) <= SAME_SPOT;
    pickThing(editor, again ? nextPick(gesture.hits, editor.picked.key) : editor.picked);
  }

  context.lastClick = at;
}

function hover(context, event) {
  const { editor, overlay, geometry } = context;
  const world = toWorld(geometry(), editor.live.game.camera.x, pointIn(overlay, event));
  editor.hover = under(editor, world)[0] ?? null;
  overlay.style.cursor = editor.hover ? 'grab' : 'default';
}

export function installPointer({ editor, overlay, geometry }) {
  const context = { editor, overlay, geometry, gesture: null, lastClick: null };

  overlay.addEventListener('pointerdown', (event) => {
    if (!editor.editing || ![0, ...PAN_BUTTONS].includes(event.button)) {
      return;
    }

    event.preventDefault();

    overlay.focus({ preventScroll: true });
    // a pointer already let go of (a very short tap) cannot be captured, and needs not be
    try {
      overlay.setPointerCapture(event.pointerId);
    } catch {
      // the drag goes on without it, inside the overlay
    }

    context.gesture = press(context, event);
    overlay.style.cursor = context.gesture.kind === 'pan' ? 'grabbing' : 'grab';
  });

  overlay.addEventListener('pointermove', (event) => {
    if (!context.gesture) {
      hover(context, event);
      return;
    }

    overlay.style.cursor = 'grabbing';
    drag(context, context.gesture, event);
  });

  overlay.addEventListener('pointerup', (event) => {
    const { gesture } = context;
    context.gesture = null;
    if (gesture) {
      release(context, gesture, pointIn(overlay, event));
    }

    hover(context, event);
  });

  overlay.addEventListener('pointerleave', () => (editor.hover = null));
  overlay.addEventListener('contextmenu', (event) => editor.editing && event.preventDefault());
  overlay.addEventListener('lostpointercapture', () => cancel(context));
  installWheel(context);

  return { cancel: () => cancel(context) };
}

// a drag let go of with Escape (or lost to another window) leaves things where they were
function cancel(context) {
  const { gesture, editor } = context;
  context.gesture = null;
  if (gesture?.moving) {
    showDrag(editor, [], gesture.ref.doc);
    return true;
  }

  return false;
}

function installWheel(context) {
  const { editor, overlay, geometry } = context;
  overlay.addEventListener(
    'wheel',
    (event) => {
      if (!editor.editing) {
        return;
      }

      event.preventDefault();
      const delta = Math.abs(event.deltaX) > Math.abs(event.deltaY) ? event.deltaX : event.deltaY;
      lookAt(editor.live, editor.live.game.camera.x + delta / geometry().scale);
    },
    { passive: false },
  );
}
