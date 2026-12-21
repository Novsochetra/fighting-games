import { mkdtemp, rm, writeFile } from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';

const PROJECT = 'SAD';
const AUTHOR = '--as=Map tour';

async function attachPicture(runTracker, key, picture) {
  // the tracker's command attaches files only from the current folder or a temp one
  const folder = await mkdtemp(path.join(os.tmpdir(), 'tour-note-'));
  try {
    const file = path.join(folder, 'tour-note.png');
    await writeFile(file, picture);
    await runTracker(['attach', key, file, AUTHOR]);
  } finally {
    await rm(folder, { recursive: true, force: true });
  }
}

// once the ticket is made the note is kept, so a picture that cannot follow it is told apart from
// a failure: saving again would make a second ticket
export async function fileNote({ title, description, picture }, runTracker) {
  const made = await runTracker([
    'create',
    PROJECT,
    `--title=${title}`,
    `--description=${description}`,
    '--json',
    AUTHOR,
  ]);
  const { key } = JSON.parse(made);

  try {
    await attachPicture(runTracker, key, picture);

    return { key, picture: true };
  } catch (error) {
    return { key, picture: false, problem: error.message };
  }
}
