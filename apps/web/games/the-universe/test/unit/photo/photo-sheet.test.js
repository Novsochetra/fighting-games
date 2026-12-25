import { describe, expect, it } from 'vitest';
import { fileNameOf } from '../../../src/photo/photo-sheet.js';

describe('the name of the file', () => {
  it('tells the place and the size, in letters any computer takes', () => {
    expect(fileNameOf('Ellalon', '4k')).toBe('the-universe-ellalon-4k.jpg');
    expect(fileNameOf('Ixdomir B / 2 ', '8k')).toBe('the-universe-ixdomir-b-2-8k.jpg');
  });
});
