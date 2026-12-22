import { writeFile } from 'node:fs/promises';
import path from 'node:path';
import {
  joinSteps,
  specFingerprint,
} from '../../../../web/games/steel-and-dust-2/dev/tour/src/editor/spec-ops.js';
import { applyStep } from './apply-step.js';
import { findDocument, readMissionFiles } from './mission-files.js';
import { loadParser } from './source-tree.js';
import { openWorkbench, sameSpec } from './workbench.js';

const refusal = (status, message) => ({ ok: false, status, message });

// Prettier is a dev tool, as Vite is, so it is imported only when an edit is saved
async function formatted(source, filePath) {
  const prettier = await import('prettier');
  const options = await prettier.resolveConfig(filePath);

  return prettier.format(source, { ...options, filepath: filePath });
}

async function stepsMade(ts, { bench, files, spec, ops }) {
  let state = { ok: true, texts: new Map(files), spec };
  for (const op of joinSteps(ops)) {
    state = await applyStep(ts, { bench, texts: state.texts, spec: state.spec, op });
    if (!state.ok) {
      return state;
    }
  }

  return state;
}

async function formattedChanges({ files, texts }, format) {
  const changed = [...texts].filter(([file, text]) => files.get(file) !== text);

  return new Map(
    await Promise.all(changed.map(async ([file, text]) => [file, await format(text, file)])),
  );
}

async function saveWith(ts, { bench, files, request, format }) {
  const [before] = await bench.evaluate([new Map()]);
  if (!before || specFingerprint(before) !== request.base) {
    return refusal(409, 'The files changed since the tour read them. Reload the tour.');
  }

  const made = await stepsMade(ts, { bench, files, spec: before, ops: request.ops });
  if (!made.ok) {
    return made;
  }

  // Prettier's layout could change what the files evaluate to, so the spec is read once more
  const written = await formattedChanges({ files, texts: made.texts }, format);
  const [after] = await bench.evaluate([written]);
  if (!after || !sameSpec(after, made.spec)) {
    return refusal(500, 'The edit came out differently once laid out; nothing was saved.');
  }

  await Promise.all([...written].map(([file, text]) => writeFile(file, text)));

  return { ok: true, files: [...written.keys()].map((file) => path.basename(file)) };
}

// an edit made in the map tour, written into the mission's own files: each step lands on the one
// number, entry or field it changes, and the files are only written once reading them gives
// exactly the spec the tour showed
export async function writeSceneEdits(gamesRoot, request, format = formatted) {
  const ts = await loadParser();
  const specAt = await findDocument(ts, { gamesRoot, ...request });
  if (!specAt) {
    const what =
      request.mission === undefined
        ? `backdrop ${request.backdrop}`
        : `mission ${request.mission + 1}`;

    return refusal(404, `${request.game} has no ${what}.`);
  }

  const { folder, files } = await readMissionFiles(ts, specAt.file);
  const { exportName } = specAt;
  const bench = await openWorkbench(ts, { folder, files, specFile: specAt.file, exportName });
  try {
    return await saveWith(ts, { bench, files, request, format });
  } finally {
    await bench.close();
  }
}
