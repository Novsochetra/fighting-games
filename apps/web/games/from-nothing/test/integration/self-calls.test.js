import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';

const SOURCE = join(import.meta.dirname, '../../src');

const namesIn = (code, pattern) => new Set([...code.matchAll(pattern)].map(([, name]) => name));

describe('the big classes', () => {
  it.each(['ui.js', 'tape.js', 'view/game.js', 'view/astronaut.js', 'view/spray.js'])(
    '%s calls only methods it has',
    (file) => {
      const code = readFileSync(join(SOURCE, file), 'utf8');
      const called = namesIn(code, /\bthis\.(\w+)\(/g);
      const methods = namesIn(code, /^ {2}(?:async )?(\w+)\(.*\{$/gm);
      const assigned = namesIn(code, /\bthis\.(\w+) \??\??=/g);

      expect(called.size).toBeGreaterThan(0);
      expect([...called].filter((name) => !methods.has(name) && !assigned.has(name))).toEqual([]);
    },
  );
});
