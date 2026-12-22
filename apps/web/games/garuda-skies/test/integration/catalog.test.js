import { existsSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';

const GAME = join(import.meta.dirname, '../..');

// A game loads nothing from the server, its tests included, so the catalog's rules for an entry
// (apps/server/src/catalog/game-entry.js) are said again here.
const TEXT_FIELDS = ['id', 'title', 'tagline', 'description', 'genre', 'players', 'cover'];
const ART_FIELDS = ['cover', 'banner', 'poster', 'screenshot'];

const read = () => JSON.parse(readFileSync(join(GAME, 'game.json'), 'utf8'));
const isText = (value) => typeof value === 'string' && value.trim() !== '';

describe('the game’s catalog entry', () => {
  it('has every text the catalog asks for, under its folder’s name', () => {
    const entry = read();

    expect(TEXT_FIELDS.filter((field) => !isText(entry[field]))).toEqual([]);
    expect(entry.id).toBe('garuda-skies');
  });

  it('names art that is in the game’s folder', () => {
    const entry = read();
    const art = ART_FIELDS.map((field) => entry[field]).filter((file) => file !== undefined);

    expect(art.filter((file) => !existsSync(join(GAME, file)))).toEqual([]);
  });

  it('gives its controls and flags in the shapes the catalog takes', () => {
    const { controls = [], pixelArt = true, listed = true } = read();

    expect(controls.every(isText)).toBe(true);
    expect([typeof pixelArt, typeof listed]).toEqual(['boolean', 'boolean']);
  });
});
