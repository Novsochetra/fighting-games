import { goToMark } from './go-to-mark.js';
import { inZone, numberMarks } from './mark-places.js';
import { showMarksStatus } from './marks-panel.js';
import { cameraOf, pickedMission, render, zoneInView } from './marks-view.js';
import { circleOfNote } from './note-circle.js';

export const NOTHING = {
  ...{ marks: [], numbered: [], stops: [], scanned: [], notChecked: [] },
  picked: null,
};

function take(context, answer) {
  if (answer.ok) {
    const { marks, stops, scanned, notChecked } = answer;
    Object.assign(context, { marks, numbered: numberMarks(marks), stops, scanned, notChecked });
  } else {
    showMarksStatus(context.panel, answer.message, 'bad');
  }

  render(context);
}

// an answer that comes after another mission was picked is not this one's
async function takeFor(context, asked) {
  const { theme } = pickedMission(context);
  const answer = await asked(theme);
  if (theme === pickedMission(context).theme) {
    take(context, answer);
  }

  return answer;
}

export const loadMarks = (context) => takeFor(context, (scene) => context.client.load(scene));

export function pickMark(context, id) {
  const { mark } = context.numbered.find((one) => one.mark.id === id);
  goToMark(context, mark);
  Object.assign(context, { picked: id, zone: mark.zone, inView: zoneInView(context) });
  render(context);
}

// the next mark comes up by itself, so a list is worked through with one button
export async function setMarkState(context, id, state) {
  const at = inZone(context.numbered, context.zone).findIndex(({ mark }) => mark.id === id);
  const answer = await takeFor(context, (scene) => context.client.setState({ scene, id, state }));

  const left = inZone(context.numbered, context.zone);
  if (answer.ok && state !== 'open' && left.length) {
    pickMark(context, left[Math.min(at, left.length - 1)].mark.id);
  }
}

export function stepMark(context, by) {
  const row = inZone(context.numbered, context.zone);
  if (!row.length) {
    return;
  }

  const at = row.findIndex(({ mark }) => mark.id === context.picked);
  const next = at < 0 ? 0 : (at + by + row.length) % row.length;
  pickMark(context, row[next].mark.id);
}

export function circleNote(context, note, words) {
  const circle = { ...circleOfNote(note, cameraOf(context).y), words };

  return takeFor(context, (scene) => context.client.circle({ scene, ...circle }));
}
