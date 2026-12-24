import { describe, expect, it } from 'vitest';
import { isToldAt } from '../../../src/hud/told-events.js';

const EVERYWHERE = -1;
const NO_FOCUS = -1;
const eventOf = (kind, planet) => ({ kind, planet });

describe('the events that are told', () => {
  it('are all those of the planet in focus, and of the whole system', () => {
    expect(isToldAt(eventOf('ice', 2), 2)).toBe(true);
    expect(isToldAt(eventOf('star', EVERYWHERE), 2)).toBe(true);
  });

  it('are only the great ones of any planet when none is in focus', () => {
    expect(isToldAt(eventOf('life', 2), NO_FOCUS)).toBe(true);
    expect(isToldAt(eventOf('sea', 2), NO_FOCUS)).toBe(true);
    expect(isToldAt(eventOf('ice', 2), NO_FOCUS)).toBe(false);
  });

  it('are none of another planet while one is in focus', () => {
    expect(isToldAt(eventOf('life', 3), 2)).toBe(false);
  });
});
