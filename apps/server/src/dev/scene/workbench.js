import { spawn } from 'node:child_process';
import { mkdir, mkdtemp, rm, writeFile } from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { withOutsideImportsPinned } from './mission-files.js';

// each try of an edit is the mission's files copied into a folder of its own with the edit in, and
// read by a fresh Node, so no module a server has loaded before stands in for a file changed since
const RUNNER = `
const jobs = JSON.parse(await new Response(process.stdin).text());
const results = [];
for (const job of jobs) {
  try {
    const module = await import(job.url);
    results.push({ ok: true, json: JSON.stringify(module[job.exportName]) });
  } catch (error) {
    results.push({ ok: false, error: String(error?.message ?? error) });
  }
}
process.stdout.write(JSON.stringify(results));
`;

const RUN_MS = 60_000;

function runJobs(jobs) {
  return new Promise((resolve, reject) => {
    const child = spawn(process.execPath, ['--input-type=module', '-e', RUNNER], {
      stdio: ['pipe', 'pipe', 'pipe'],
      timeout: RUN_MS,
    });

    const out = [];
    const errors = [];
    child.stdout.on('data', (chunk) => out.push(chunk));
    child.stderr.on('data', (chunk) => errors.push(chunk));

    child.on('error', reject);
    child.on('close', (code) => {
      if (code !== 0) {
        reject(new Error(`Reading the mission failed: ${Buffer.concat(errors).toString()}`));
        return;
      }

      resolve(JSON.parse(Buffer.concat(out).toString()));
    });

    child.stdin.end(JSON.stringify(jobs));
  });
}

export async function openWorkbench(ts, { folder, files, specFile, exportName }) {
  const root = await mkdtemp(path.join(os.tmpdir(), 'scene-edit-'));

  const pinned = new Map();
  function pin(file, text) {
    const key = `${file}\n${text}`;
    if (!pinned.has(key)) {
      pinned.set(key, withOutsideImportsPinned(ts, { file, text }));
    }

    return pinned.get(key);
  }

  let made = 0;
  async function writeVariant(texts) {
    const dir = path.join(root, String(made++));
    await mkdir(dir);
    await Promise.all(
      [...files.keys()].map((file) =>
        writeFile(
          path.join(dir, path.relative(folder, file)),
          pin(file, texts.get(file) ?? files.get(file)),
        ),
      ),
    );

    return { url: pathToFileURL(path.join(dir, path.relative(folder, specFile))).href, exportName };
  }

  // what the spec is with each of these sets of the files' texts (a file left out is as it is on
  // disk); a set that breaks it gives null
  async function evaluate(variants) {
    const jobs = [];
    for (const texts of variants) {
      jobs.push(await writeVariant(texts));
    }

    const results = await runJobs(jobs);

    return results.map((result) => (result.ok && result.json ? JSON.parse(result.json) : null));
  }

  return { evaluate, close: () => rm(root, { recursive: true, force: true }) };
}

function sorted(value) {
  if (Array.isArray(value)) {
    return value.map(sorted);
  }

  if (value && typeof value === 'object') {
    return Object.fromEntries(
      Object.keys(value)
        .sort()
        .map((key) => [key, sorted(value[key])]),
    );
  }

  return value;
}

// two specs are the same spec whatever order their objects' keys were written in
export function sameSpec(first, second) {
  return JSON.stringify(sorted(first)) === JSON.stringify(sorted(second));
}
