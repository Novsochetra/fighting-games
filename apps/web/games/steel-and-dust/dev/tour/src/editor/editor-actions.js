import { VIEW_WIDTH } from '../../../../src/config.js';
import { startEditing, stopEditing } from './edit-mode.js';
import {
  commitEdit,
  currentSpec,
  notify,
  pickThing,
  rebuildThings,
  sceneChanged,
} from './editor.js';
import { changedMissions, forget, redo, specOf, undo } from './edit-session.js';
import { lookAt, showMission } from './live-mission.js';
import { behindOps, canCopy, copyOps, fieldOps, moveOps, removeOps } from './moves.js';
import { inView } from './screen-map.js';

// an undo may take back a step on another mission than the one in play: that mission is laid out
// again for when it is played
function stepped(context, step) {
  if (!step) {
    return false;
  }

  if (step.mission === context.live.game.missionIndex) {
    sceneChanged(context.editor);
  } else {
    showMission(context.live, step.mission, specOf(context.session, step.mission));
  }

  notify(context.editor);

  return true;
}

function withPicked(context, make) {
  const { editor } = context;
  if (!editor.picked) {
    return false;
  }

  const { ops, pick } = make(currentSpec(editor), editor.picked.ref);
  commitEdit(editor, ops, { pick });

  return true;
}

function cycle(context, direction) {
  const { editor, live } = context;
  rebuildThings(editor);

  const shown = editor.things
    .filter((found) => inView(live.game.camera.x, found.box))
    .sort((first, second) => first.box.left - second.box.left || first.layer - second.layer);

  const at = shown.findIndex((found) => found.key === editor.picked?.key);
  const next = shown[(at + direction + shown.length) % shown.length];
  pickThing(editor, at < 0 && direction < 0 ? shown[shown.length - 1] : (next ?? null));

  return true;
}

function discard(context) {
  const { session, live, win } = context;
  const count = session.steps.length;
  if (!count || !win.confirm(`Discard ${count} change${count === 1 ? '' : 's'} not saved?`)) {
    return true;
  }

  for (const mission of changedMissions(session)) {
    forget(session, mission);
    showMission(live, mission, specOf(session, mission));
  }

  sceneChanged(context.editor);

  return true;
}

function toggle(context) {
  if (context.editor.editing) {
    stopEditing(context);
  } else {
    startEditing(context);
  }

  return true;
}

function escape(context) {
  if (context.pointer.cancel()) {
    return true;
  }

  if (context.editor.picked) {
    pickThing(context.editor, null);
  } else {
    stopEditing(context);
  }

  return true;
}

const copyOf = (spec, ref) =>
  canCopy(ref)
    ? { ops: copyOps(spec, ref), pick: { ...ref, index: ref.index + 1 } }
    : { ops: [], pick: ref };

// what the keys, the buttons and the fields do; each says it was the editor's (true)
export function createActions(context) {
  const { session } = context;
  const edit = (make) => withPicked(context, make);

  return {
    toggle: () => toggle(context),
    undo: () => stepped(context, undo(session)),
    redo: () => stepped(context, redo(session)),

    save: () => {
      context.save();

      return true;
    },

    nudge: (dx, dy) => edit((spec, ref) => ({ ops: moveOps(spec, ref, { dx, dy }), pick: ref })),
    remove: () => edit((_, ref) => ({ ops: removeOps(ref), pick: null })),
    copy: () => edit(copyOf),
    behind: () => edit((spec, ref) => ({ ops: behindOps(spec, ref), pick: ref })),

    setField: (field, value) =>
      edit((spec, ref) => ({ ops: fieldOps(spec, ref, { field, value }), pick: ref })),

    cycle: (direction) => cycle(context, direction),

    pan: (direction) => {
      lookAt(context.live, context.live.game.camera.x + direction * VIEW_WIDTH);

      return true;
    },

    escape: () => escape(context),
    discard: () => discard(context),
  };
}
