import { describe, expect, it } from 'vitest';
import { readNote } from '../../../../src/dev/notes/read-note.js';

const PNG = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a, 1, 2, 3]);
const picture = `data:image/png;base64,${PNG.toString('base64')}`;
const note = { title: 'Tour note: tree floats', description: 'tree floats', picture };

describe('reading a note of the tour', () => {
  it('takes its title, its text and its picture as bytes', () => {
    const { ok, value } = readNote(note);

    expect(ok).toBe(true);
    expect(value).toEqual({ title: note.title, description: note.description, picture: PNG });
  });

  it.each([
    ['nothing', null],
    ['no title', { ...note, title: ' ' }],
    ['a title over the 300 characters the tracker takes', { ...note, title: 'x'.repeat(301) }],
    ['text no command can be given', { ...note, description: 'a\0b' }],
    ['no picture', { ...note, picture: undefined }],
    ['a picture that is not a PNG', { ...note, picture: 'data:image/png;base64,aGVsbG8=' }],
    ['an address of a picture', { ...note, picture: 'https://example.com/a.png' }],
  ])('refuses %s', (_, body) => {
    expect(readNote(body)).toEqual({ ok: false });
  });
});
