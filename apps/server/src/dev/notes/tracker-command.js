import { execFile } from 'node:child_process';
import { existsSync } from 'node:fs';
import path from 'node:path';

const COMMAND_FILE = path.join('project-tracker', 'apps', 'agent', 'dist', 'cli.js');
const RUN_MS = 60_000;

// the tracker's repo is checked out beside this one, but a worktree of this one lies deeper, so
// every folder above is looked in
export function findTrackerCommand(from, exists = existsSync) {
  const folder = path.dirname(from);
  if (folder === from) {
    return null;
  }

  const file = path.join(folder, COMMAND_FILE);

  return exists(file) ? file : findTrackerCommand(folder, exists);
}

const problemOf = (error, stderr) => stderr.trim().replace(/^Error: /, '') || error.message;

// the tracker's own command keeps the user's sign-in, so this server never reads or holds it
export function createTrackerCommand(file) {
  return (args) =>
    new Promise((resolve, reject) => {
      if (!file) {
        reject(new Error('The project-tracker folder is not beside this one, or is not built.'));
        return;
      }

      execFile(process.execPath, [file, ...args], { timeout: RUN_MS }, (error, stdout, stderr) =>
        error ? reject(new Error(problemOf(error, stderr))) : resolve(stdout),
      );
    });
}
