import path from 'node:path';
import { SCAN_FILE, readJsonFile } from '../scan/scan-folder.js';

const NO_MARKS = { checked: [], notChecked: [], marks: [] };

const isWhole = ({ kind }) => kind === 'full';
const stopOf = ({ zone, x, y }) => ({ zone, x, y });

// `stops` go with the marks because the far layers drift against the road: a mark on one is right only
// where the camera stood for its picture
export async function readChecked(folder) {
  const scan = await readJsonFile(path.join(folder, SCAN_FILE));
  const { checked, notChecked, marks } =
    (await readJsonFile(path.join(folder, 'marks.json'))) ?? NO_MARKS;

  return {
    checked,
    notChecked,
    marks,
    scanned: scan ? [...new Set(scan.shots.map(({ zone }) => zone))] : [],
    stops: scan ? scan.shots.filter(isWhole).map(stopOf) : [],
  };
}
