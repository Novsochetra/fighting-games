import { MISSIONS } from '../../../../src/data/missions/index.js';
import { describeStep, tagOf } from './describe.js';
import { record, specOf } from './edit-session.js';
import { createMasks, thingsAt } from './hit-test.js';
import { layerObjects } from './layer-objects.js';
import { showDoc } from './live-mission.js';
import { PICKED_AT_FIRST } from './object-kinds.js';
import { sceneObjects } from './scene-objects.js';
import { entryAt } from './spec-ops.js';

// `preview` is the document a drag shows while it goes on ({ doc, spec }), not kept until the drag
// is let go of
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

// the painted backdrop of the mission in play, by its theme's name
export const themeOf = (editor) => MISSIONS[missionOf(editor)].theme;

export const zoneLabels = (editor) => MISSIONS[missionOf(editor)].zones.map((zone) => zone.label);

export function specFor(editor, doc) {
  return editor.preview?.doc === doc ? editor.preview.spec : specOf(editor.session, doc);
}

export function currentSpec(editor) {
  return specFor(editor, missionOf(editor));
}

export function notify(editor) {
  editor.listeners.forEach((listener) => listener());
}

export function refreshScene(editor, doc = missionOf(editor)) {
  showDoc(editor.live, doc, specFor(editor, doc));
  editor.stale = true;
}

function layersOf(editor, { view, mission }) {
  if (!editor.picks.has('layers')) {
    return [];
  }

  const theme = themeOf(editor);
  const cameraX = editor.live.game.camera.x;

  return layerObjects({ theme, spec: specFor(editor, theme), view, mission, cameraX });
}

export function rebuildThings(editor) {
  const view = editor.live.handle.view();
  const mission = MISSIONS[missionOf(editor)];
  const spec = currentSpec(editor);
  const scene = view ? sceneObjects({ spec, mission, view, picks: editor.picks }) : [];
  editor.things = [...layersOf(editor, { view, mission }), ...scene];

  // a painted layer is laid side by side along its zone: the copy picked stays picked
  const same = editor.things.filter((found) => found.key === editor.picked?.key);
  const left = editor.picked?.box.left;
  editor.picked = same.find((found) => found.box.left === left) ?? same[0] ?? null;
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
  const { picked } = editor;
  const spec = picked && specFor(editor, picked.ref.doc);

  return picked && entryAt(spec, picked.ref) !== undefined
    ? { thing: picked, label: tagOf(spec, picked.ref) }
    : null;
}

// a drag shows the document it would make without keeping it
export function showDrag(editor, ops, doc) {
  const { session } = editor;
  const probe = { ...session, working: new Map(session.working), steps: [...session.steps] };
  editor.preview = ops.length ? { doc, spec: record(probe, { doc, ops, label: '' }) } : null;
  refreshScene(editor, doc);
}

export function keyOf(ref) {
  return ref.at ? `${ref.doc}/${ref.at.join('/')}` : `${ref.zone}/${ref.list}/${ref.index}`;
}

function findThing(editor, ref) {
  return ref ? (editor.things.find((found) => found.key === keyOf(ref)) ?? null) : null;
}

// letting go of a drag, or a field, a key or a button, keeps the edit as one step on its document;
// `pick` names what is picked after it (a copy, nothing once a thing is deleted)
export function commitEdit(editor, ops, { doc, pick } = {}) {
  editor.preview = null;
  if (ops.length) {
    const label = describeStep(specOf(editor.session, doc), ops, zoneLabels(editor));
    record(editor.session, { doc, ops, label });
  }

  refreshScene(editor, doc);
  rebuildThings(editor);
  pickThing(editor, pick === undefined ? editor.picked : findThing(editor, pick));
}

// after an undo the picked thing is found again where it was, if it is still there
export function sceneChanged(editor, doc = missionOf(editor)) {
  editor.preview = null;
  refreshScene(editor, doc);
  rebuildThings(editor);
  pickThing(editor, editor.picked && findThing(editor, editor.picked.ref));
}
