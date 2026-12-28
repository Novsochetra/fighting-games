import { execFile } from 'node:child_process';
import { existsSync } from 'node:fs';
import path from 'node:path';

const PLACE = path.join('pixel-ai-engine', 'scene-checker');
const MOST_OUTPUT = 16 * 1024 * 1024;
const MISSING =
  'The scene checker is not on this computer: put pixel-ai-engine beside this repository, or set SCENE_CHECKER to its scene-checker folder.';

// its repo is checked out beside this one, but a worktree of this one lies deeper, so every folder
// above is looked in
export function findChecker(from, { env = process.env, exists = existsSync } = {}) {
  if (env.SCENE_CHECKER) {
    return env.SCENE_CHECKER;
  }

  const folder = path.dirname(from);
  if (folder === from) {
    return null;
  }

  const place = path.join(folder, PLACE);

  return exists(place) ? place : findChecker(folder, { env, exists });
}

const lastLine = (text) => text.trim().split('\n').at(-1);

// the checker alone writes marks.json and its book: it also remembers what the user said of a mark
// for the scans to come
export function createCheckerCommand(folder) {
  return (args) =>
    new Promise((resolve, reject) => {
      if (!folder) {
        reject(new Error(MISSING));
        return;
      }

      const command = ['run', '--project', folder, 'scene-checker', ...args];
      execFile('uv', command, { maxBuffer: MOST_OUTPUT }, (error, output, problem) =>
        error ? reject(new Error(lastLine(problem) || error.message)) : resolve(output),
      );
    });
}
