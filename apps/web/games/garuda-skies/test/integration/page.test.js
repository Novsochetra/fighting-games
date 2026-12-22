import { existsSync, readFileSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { WORLDS } from '../../src/data/worlds.js';

const GAME = join(import.meta.dirname, '../..');
const PAGE = readFileSync(join(GAME, 'index.html'), 'utf8');
const SITE_PATH = 'https://www.khmerarcade.games/games/garuda-skies/';

const named = [...PAGE.matchAll(/\b(?:href|src)="([^"]+)"/g)].map((match) => match[1]);
const local = named.filter((address) => !/^(https?:|\/)/.test(address));
const ownPreviews = [...PAGE.matchAll(/content="([^"]+\.(?:jpg|png))"/g)].map(([, url]) =>
  url.replace(SITE_PATH, ''),
);
const missing = (files, folder = '') =>
  files.filter((file) => !existsSync(join(GAME, folder, file)));

describe('the game’s page', () => {
  it('names only files that exist', () => {
    expect(local).toContain('src/main.js');
    expect(missing(local)).toEqual([]);
  });

  it('shows a link preview that exists', () => {
    expect(ownPreviews.length).toBeGreaterThan(0);
    expect(missing(ownPreviews)).toEqual([]);
  });

  it('installs with icons that exist', () => {
    const file = 'assets/manifest.webmanifest';
    expect(missing([file])).toEqual([]);
    const { icons } = JSON.parse(readFileSync(join(GAME, file), 'utf8'));

    expect(
      missing(
        icons.map(({ src }) => src),
        'assets',
      ),
    ).toEqual([]);
  });

  it('has a picture of each world for the map table', () => {
    expect(missing(WORLDS.map(({ id }) => `assets/maps/${id}.png`))).toEqual([]);
  });

  it('has every element the boot looks for', () => {
    const app = readdirSync(join(GAME, 'src/app'))
      .map((file) => readFileSync(join(GAME, 'src/app', file), 'utf8'))
      .join('\n');
    const asked = [...app.matchAll(/getElementById\('([\w-]+)'\)/g)].map((match) => match[1]);

    expect(asked.length).toBeGreaterThan(3);
    expect(asked.filter((id) => !PAGE.includes(`id="${id}"`))).toEqual([]);
    expect(PAGE).toContain('class="fault-reason"');
  });
});
