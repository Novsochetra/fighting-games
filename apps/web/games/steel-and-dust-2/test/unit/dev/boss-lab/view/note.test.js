import { describe, expect, it } from 'vitest';
import { noteOf } from '../../../../../dev/boss-lab/src/view/note.js';

const written = noteOf({
  words: 'The fist is too slow\nMake it faster',
  boss: 'Siege Brute',
  scene: { id: 'hammer-hits', name: 'Hits a hero who stands still' },
  at: 50,
  told: 'Siege Hammer · pose fist 2',
  address: 'http://localhost/dev/boss-lab/#hammer-hits/51',
});

describe('a note on a frame', () => {
  it('has the first line of the words and the frame in its title', () => {
    expect(written.title).toBe(
      'Boss note: The fist is too slow (Siege Brute, Hits a hero who stands still, frame 51)',
    );
  });

  it('keeps all the words and how to see the frame again', () => {
    expect(written.description).toContain('Make it faster');
    expect(written.description).toContain('#hammer-hits/51');
    expect(written.description).toContain('pose fist 2');
  });
});
