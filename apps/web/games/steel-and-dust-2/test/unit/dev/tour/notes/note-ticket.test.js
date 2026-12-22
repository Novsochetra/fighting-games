import { describe, expect, it } from 'vitest';

import { noteTicket, rideTicket } from '../../../../../dev/tour/src/notes/note-ticket.js';

const mission = {
  number: '16',
  name: 'Preah Vihear',
  length: 2000,
  zones: [
    { label: 'The Road', left: 0, right: 1000 },
    { label: 'The Stairs', left: 1000, right: 2000 },
  ],
};
const area = { left: 50, top: 40, width: 60, height: 30 };
const ticket = (change) =>
  noteTicket({ mission, words: 'tree floats', area, cameraX: 1100.4, pieces: [], ...change });

describe('the ticket of a note on a ride', () => {
  it('says which ride and how far along it, and names no spot on the road', () => {
    const [road, stairs] = mission.zones;
    const exit = { kind: 'lift', ride: 480, art: 'basket' };
    const { title, description } = rideTicket({
      mission: { ...mission, zones: [{ ...road, exit }, stairs] },
      words: 'rope is too thin',
      area,
      ride: { zone: 0, share: 0.25 },
    });

    expect(title).toBe(
      'Tour note: rope is too thin (16 Preah Vihear, lift up from The Road to The Stairs)',
    );
    expect(description).toContain('25% of the way, tick 120 of 480');
    expect(description).toContain('**Ride art:** basket');
    expect(description).toContain('x 50 to 110, y 40 to 70 from the top of the view');
    expect(description).not.toContain('On the road');
  });
});

describe('the ticket of a note', () => {
  it('says what is wrong and where, in the zone and on the road', () => {
    const { title, description } = ticket({ pieces: ['The Stairs · tree · x 160'] });

    expect(title).toBe('Tour note: tree floats (16 Preah Vihear, The Stairs)');
    expect(description).toMatch(/^tree floats\n/);
    expect(description).toContain('mission 16 Preah Vihear, zone 2 The Stairs');
    expect(description).toContain('x 150 to 210 from its left wall');
    expect(description).toContain('x 1150 to 1210, y 40 to 70 from the top of the view');
    expect(description).toContain('- The Stairs · tree · x 160');
  });

  it('keeps the title to one short line and the words whole', () => {
    const words = `${'long '.repeat(40)}\nsecond line`;
    const { title, description } = ticket({ words });

    expect(title.length).toBeLessThan(150);
    expect(title).not.toContain('second line');
    expect(description).toContain(words);
  });
});
