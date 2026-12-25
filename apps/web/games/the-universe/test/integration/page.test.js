import { existsSync, readFileSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';

const GAME = join(import.meta.dirname, '../..');
const PAGE = readFileSync(join(GAME, 'index.html'), 'utf8');
const SITE_PATH = 'https://www.khmerarcade.games/games/the-universe/';
const ART_FIELDS = ['cover', 'banner', 'poster', 'screenshot'];

const named = [...PAGE.matchAll(/\b(?:href|src)="([^"]+)"/g)].map((match) => match[1]);
const readGameJson = (file) => JSON.parse(readFileSync(join(GAME, file), 'utf8'));
const missing = (files, folder = '') =>
  files.filter((file) => !existsSync(join(GAME, folder, file)));

describe('the game’s page', () => {
  it('names only files that exist', () => {
    const local = named.filter((address) => !/^(https?:|\/|\.\.)/.test(address));

    expect(local).toContain('src/main.js');
    expect(missing(local)).toEqual([]);
  });

  it('loads nothing from another site', () => {
    const elsewhere = named.filter((address) => /^https?:/.test(address));

    expect(elsewhere).toEqual([SITE_PATH]);
  });

  it('shows a link preview and installs with icons that exist', () => {
    const preview = PAGE.match(/content="([^"]+title-screen\.jpg)"/)[1].replace(SITE_PATH, '');
    const { icons } = readGameJson('assets/manifest.webmanifest');

    expect(missing([preview])).toEqual([]);
    expect(
      missing(
        icons.map(({ src }) => src),
        'assets',
      ),
    ).toEqual([]);
  });

  it('is in the catalog under its folder’s name, with art that exists', () => {
    const entry = readGameJson('game.json');

    expect(entry.id).toBe('the-universe');
    expect(missing(ART_FIELDS.map((field) => entry[field]))).toEqual([]);
  });

  it('has a way back to the arcade', () => {
    expect(PAGE).toMatch(/<a href="\/" data-leave>/);
  });

  it('has every element the code looks for', () => {
    const code = readdirSync(join(GAME, 'src'))
      .filter((file) => file.endsWith('.js'))
      .map((file) => readFileSync(join(GAME, 'src', file), 'utf8'))
      .join('\n');
    const asked = [...code.matchAll(/(?:\$|getElementById)\('([\w-]+)'\)/g)].map(([, id]) => id);
    const made = [...code.matchAll(/\bid: '([\w-]+)'/g)].map(([, id]) => id);

    expect(asked.length).toBeGreaterThan(20);
    expect(asked.filter((id) => !PAGE.includes(`id="${id}"`) && !made.includes(id))).toEqual([]);
  });
});
