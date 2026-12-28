import { mkdir, readFile, rename, rm, writeFile } from 'node:fs/promises';
import path from 'node:path';

export const SCAN_FILE = 'scan.json';
const SHOTS = 'shots';

// one folder a mission: a scan of one zone keeps what is known of the others
export const scanFolder = (scansRoot, { game, scene }) => path.join(scansRoot, game, scene);

export const readJsonFile = async (file) =>
  JSON.parse(await readFile(file, 'utf8').catch(() => 'null'));

// written beside and moved into place, so the checker or the page never reads half a file
export async function writeJsonFile(file, value) {
  const beside = `${file}.${process.pid}.new`;
  await writeFile(beside, `${JSON.stringify(value, null, 2)}\n`);
  await rename(beside, file);
}

const fileOf = ({ zone, kind, x, y }) => `${SHOTS}/${zone}_${x}_${y}_${kind}.png`;

async function writeShot(folder, { png, ...shot }) {
  const file = fileOf(shot);
  await writeFile(path.join(folder, file), png);

  return { file, ...shot };
}

// a zone scanned again has all its former pictures taken away, as its camera may stand elsewhere now
export async function writeScan(folder, { head, shots }) {
  await mkdir(path.join(folder, SHOTS), { recursive: true });

  const former = await readJsonFile(path.join(folder, SCAN_FILE));
  const ids = new Set(head.zones.map(({ id }) => id));
  const again = new Set(shots.map(({ zone }) => zone));
  const kept = (former?.shots ?? []).filter(({ zone }) => ids.has(zone) && !again.has(zone));

  const keptFiles = new Set(kept.map(({ file }) => file));
  const stale = (former?.shots ?? []).filter(({ file }) => !keptFiles.has(file));
  await Promise.all(stale.map(({ file }) => rm(path.join(folder, file), { force: true })));

  const written = await Promise.all(shots.map((shot) => writeShot(folder, shot)));
  const scan = { version: 1, ...head, shots: [...kept, ...written] };
  await writeJsonFile(path.join(folder, SCAN_FILE), scan);

  return scan;
}
