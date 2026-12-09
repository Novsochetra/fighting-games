import { readJson, writeJson } from '../../host/src/json-storage.js';

// a test play marks where a hero fell in this computer's own storage, never on a server, and the
// map editor of the same address reads it back; the newest marks are kept so storage stays small
const MOST_MARKS = 4000;

export const marksKey = (kit) => `map-marks.${kit}`;

export const readMarks = (storage, kit) => readJson(storage, marksKey(kit), []);

export function addMark(storage, kit, mark) {
  const marks = [...readMarks(storage, kit), mark].slice(-MOST_MARKS);

  return writeJson(storage, marksKey(kit), marks);
}

export function clearMarks(storage, kit, map) {
  const kept = readMarks(storage, kit).filter((mark) => mark.map !== map);

  return writeJson(storage, marksKey(kit), kept);
}

export const marksOn = (marks, map) => marks.filter((mark) => mark.map === map);
