import { MISSIONS } from '../../../../src/data/missions/index.js';
import { describeStep, tagOf } from './describe.js';
import { record, specOf } from './edit-session.js';
import { createMasks, thingsAt } from './hit-test.js';
import { showMission } from './live-mission.js';
import { PICKED_AT_FIRST } from './object-kinds.js';
import { sceneObjects } from './scene-objects.js';
import { entryAt } from './spec-ops.js';

// `preview` is the spec a drag shows while it goes on, not kept until the drag is let go of
export function createEditor({ doc, live, session }) {
  return {
    live,
    session,
    maskOf: createMasks(doc),
    editing: false,
    picks: new Set(PICKED_AT_FIRST),
    outlines: true,
    things: [],
    picked: null,
    hover: null,
    preview: null,
    stale: true,
    listeners: new Set(),
  };
}

export const missionOf = (editor) => editor.live.game.missionIndex;

export const zoneLabels = (editor) => MISSIONS[missionOf(editor)].zones.map((zone) => zone.label);

export function currentSpec(editor) {
  return editor.preview ?? specOf(editor.session, missionOf(editor));
}

export function notify(editor) {
  editor.listeners.forEach((listener) => listener());
}

export function refreshScene(editor) {
  showMission(editor.live, missionOf(editor), currentSpec(editor));
  editor.stale = true;
}

export function rebuildThings(editor) {
  const view = editor.live.handle.view();
  const mission = MISSIONS[missionOf(editor)];
  const spec = currentSpec(editor);
  editor.things = view ? sceneObjects({ spec, mission, view, picks: editor.picks }) : [];

  const key = editor.picked?.key;
  editor.picked = editor.things.find((found) => found.key === key) ?? null;
  editor.stale = false;
}

export function under(editor, point) {
  return thingsAt(editor.things, point, editor.maskOf);
}

export function pickThing(editor, thing) {
  editor.picked = thing && editor.picks.has(thing.ref.list) ? thing : null;
  notify(editor);
}

export function pickedTag(editor) {
  const spec = currentSpec(editor);
  const { picked } = editor;

  return picked && entryAt(spec, picked.ref) !== undefined
    ? { thing: picked, label: tagOf(spec, picked.ref) }
    : null;
}

// a drag shows the spec it would make without keeping it
export function showDrag(editor, ops) {
  const mission = missionOf(editor);
  const { session } = editor;
  const probe = { ...session, working: new Map(session.working), steps: [...session.steps] };
  editor.preview = ops.length ? record(probe, { mission, ops, label: '' }) : null;
  refreshScene(editor);
}

function findThing(editor, ref) {
  const key = ref && `${ref.zone}/${ref.list}/${ref.index}`;

  return editor.things.find((found) => found.key === key) ?? null;
}

// letting go of a drag, or a field, a key or a button, keeps the edit as one step; `pick` names
// what is picked after it (a copy, nothing once a thing is deleted)
export function commitEdit(editor, ops, { pick } = {}) {
  editor.preview = null;
  if (ops.length) {
    const mission = missionOf(editor);
    const label = describeStep(specOf(editor.session, mission), ops, zoneLabels(editor));
    record(editor.session, { mission, ops, label });
  }

  refreshScene(editor);
  rebuildThings(editor);
  pickThing(editor, pick === undefined ? editor.picked : findThing(editor, pick));
}

// after an undo the picked thing is found again where it was, if it is still there
export function sceneChanged(editor) {
  editor.preview = null;
  refreshScene(editor);
  rebuildThings(editor);
  pickThing(editor, editor.picked && findThing(editor, editor.picked.ref));
}
