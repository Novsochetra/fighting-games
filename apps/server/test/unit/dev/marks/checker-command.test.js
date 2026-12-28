import path from 'node:path';
import { describe, expect, it } from 'vitest';
import { createCheckerCommand, findChecker } from '../../../../src/dev/marks/checker-command.js';

const ROOT = path.resolve('/work');
const CHECKER = path.join(ROOT, 'pixel-ai-engine', 'scene-checker');
const TREE = path.join(ROOT, 'games', 'trees', 'one');

describe('finding the scene checker', () => {
  it('looks beside every folder above this one, so a worktree finds it too', () => {
    const exists = (place) => place === CHECKER;

    expect(findChecker(TREE, { env: {}, exists })).toBe(CHECKER);
  });

  it('takes the folder SCENE_CHECKER names before any other', () => {
    const env = { SCENE_CHECKER: '/elsewhere' };

    expect(findChecker(TREE, { env, exists: () => true })).toBe('/elsewhere');
  });

  it('says how to get it when it is nowhere', async () => {
    const folder = findChecker(TREE, { env: {}, exists: () => false });

    expect(folder).toBeNull();
    await expect(createCheckerCommand(folder)(['check'])).rejects.toThrow(/SCENE_CHECKER/);
  });
});
