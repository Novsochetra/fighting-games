import { mkdtemp, rm, writeFile } from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import {
  createTrackerCommand,
  findTrackerCommand,
} from '../../../../src/dev/notes/tracker-command.js';

const COMMAND = path.join('/work', 'project-tracker', 'apps', 'agent', 'dist', 'cli.js');

describe("finding the tracker's command", () => {
  it('finds it beside the repo, from a checkout or a worktree deep inside it', () => {
    const exists = (file) => file === COMMAND;

    expect(findTrackerCommand('/work/games/apps/server', exists)).toBe(COMMAND);
    expect(findTrackerCommand('/work/games/.claude/worktrees/a/apps', exists)).toBe(COMMAND);
  });

  it('gives none where there is none', () => {
    expect(findTrackerCommand('/work/games', () => false)).toBeNull();
  });
});

describe("running the tracker's command", () => {
  let folder;
  let file;

  beforeEach(async () => {
    folder = await mkdtemp(path.join(os.tmpdir(), 'tracker-command-'));
    file = path.join(folder, 'cli.cjs');
  });

  afterEach(() => rm(folder, { recursive: true, force: true }));

  it('gives what it prints, its arguments passed as they are', async () => {
    await writeFile(file, 'process.stdout.write(JSON.stringify(process.argv.slice(2)))');
    const args = ['create', '--title=$(whoami) "a" `b`'];

    expect(JSON.parse(await createTrackerCommand(file)(args))).toEqual(args);
  });

  it('fails with what it says went wrong', async () => {
    await writeFile(file, "process.stderr.write('Error: Log in first.\\n'); process.exitCode = 1;");

    await expect(createTrackerCommand(file)([])).rejects.toThrow(/^Log in first\.$/);
  });

  it('says so when the tracker is not on this computer', async () => {
    await expect(createTrackerCommand(null)([])).rejects.toThrow(/project-tracker folder/);
  });
});
