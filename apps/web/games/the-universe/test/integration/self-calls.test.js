import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';

const SOURCE = join(import.meta.dirname, '../../src');

const read = (file) => readFileSync(join(SOURCE, file), 'utf8');
const namesIn = (code, pattern) => new Set([...code.matchAll(pattern)].map(([, name]) => name));

function membersOf(code) {
  const methods = namesIn(code, /^ {2}(?:async )?(\w+)\(.*\{$/gm);
  const assigned = namesIn(code, /\bthis\.(\w+) \??\??=/g);

  return new Set([...methods, ...assigned]);
}

const missingFrom = (code, called) => [...called].filter((name) => !membersOf(code).has(name));

describe('the big classes', () => {
  it.each([
    'ui.js',
    'tape.js',
    'view/game.js',
    'view/voyage.js',
    'view/astronaut.js',
    'view/spray.js',
    'hud/inspect/inspector.js',
  ])('%s calls only methods it has', (file) => {
    const code = read(file);
    const called = namesIn(code, /\bthis\.(\w+)\(/g);

    expect(called.size).toBeGreaterThan(0);
    expect(missingFrom(code, called)).toEqual([]);
  });

  it.each([
    'hud/commands.js',
    'hud/inspect/actions.js',
    'hud/inspect/inspector.js',
    'input/install-input.js',
    'sound/scene.js',
  ])('%s asks the screen only for what it has', (file) => {
    const asked = namesIn(read(file), /\bui\.(\w+)/g);

    expect(asked.size).toBeGreaterThan(0);
    expect(missingFrom(read('ui.js'), asked)).toEqual([]);
  });
});
