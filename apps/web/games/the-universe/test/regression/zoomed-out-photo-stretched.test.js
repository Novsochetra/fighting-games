// @vitest-environment happy-dom
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { expect, it, vi } from 'vitest';
import { PhotoMode } from '../../src/photo/photo-mode.js';

const PAGE = readFileSync(join(import.meta.dirname, '../../index.html'), 'utf8');

it('keeps a planet round when a photo zooms out, by moving the camera back', () => {
  document.body.innerHTML = PAGE.match(/<div id="photoFrame"[\s\S]*?<\/dialog>/)[0];
  const game = { lens: 1, mode: 'ship', sail: { dist: 34 }, size: { w: 1600, h: 1000 } };
  const photo = new PhotoMode({
    game,
    find: (id) => document.getElementById(id),
    body: document.body,
    onOpen: vi.fn(),
  });

  photo.toggle();
  photo.zoom(0.5);

  expect(game.lens).toBe(1);
  expect(game.sail.dist).toBe(68);
});
