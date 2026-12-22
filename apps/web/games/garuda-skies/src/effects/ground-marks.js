import { MARK_LIMIT, WAKE_LIMIT } from '../engine/limits.js';
import { offsetBetween } from '../lib/wrapped.js';
import { keepIf } from './puff-cloud.js';

export const MARK = { scorch: 0, foam: 1 };

const MARK_LIFE = { [MARK.scorch]: 40, [MARK.foam]: 15 };
const WAKE_LIFE = 6.5;

function writeMarks(sheet, marks, eye) {
  const latest = marks.slice(-MARK_LIMIT);
  latest.forEach((mark, i) => {
    const [x, , deep] = offsetBetween(eye, mark.spot);
    sheet.spots.set([x, deep, mark.radius, mark.age], i * 4);
    sheet.kinds[i] = mark.kind;
  });
  sheet.count = latest.length;

  return sheet;
}

function writeWake(sheet, ripples, eye) {
  ripples.forEach((ripple, i) => {
    const [x, , deep] = offsetBetween(eye, ripple.spot);
    sheet.spots.set([x, deep, ripple.age, ripple.strength], i * 4);
  });
  sheet.count = ripples.length;

  return sheet;
}

const createSheets = () => ({
  marks: { count: 0, spots: new Float32Array(MARK_LIMIT * 4), kinds: new Float32Array(MARK_LIMIT) },
  wake: { count: 0, spots: new Float32Array(WAKE_LIMIT * 4) },
});

export function createGroundMarks() {
  const marks = [];
  const wake = [];
  const flash = { spot: [0, 0, 0], power: 0 };
  const sheets = createSheets();
  let head = null;

  return {
    addMark: (mark) => marks.push({ age: 0, ...mark }),
    addWake: (ripple) => wake.push({ age: 0, ...ripple }),
    lastWake: () => wake[wake.length - 1],
    flash: (spot, power) => Object.assign(flash, { spot, power }),

    // The freshest foam sits right under the jet, not at the last spot written down.
    headWake: (ripple) => {
      head = ripple && { age: 0, ...ripple };
    },

    update: (seconds) => {
      [...marks, ...wake].forEach((mark) => {
        mark.age += seconds;
      });
      keepIf(marks, (mark) => mark.age < MARK_LIFE[mark.kind]);
      keepIf(wake, (ripple) => ripple.age < WAKE_LIFE);
      flash.power *= Math.exp(-3.6 * seconds);
    },

    write: (eye) => {
      const ripples = head ? [...wake.slice(1 - WAKE_LIMIT), head] : wake.slice(-WAKE_LIMIT);

      return {
        marks: writeMarks(sheets.marks, marks, eye),
        wake: writeWake(sheets.wake, ripples, eye),
        flash: new Float32Array([...offsetBetween(eye, flash.spot), flash.power]),
      };
    },
  };
}
