import { describe, expect, it } from 'vitest';
import { firstFlight, firstSteps } from '../../../src/hud/first-steps.js';
import { padLabels } from '../../../src/hud/pad-labels.js';

const KEYBOARD_WORDS = /space|shift|wasd|click|\bkey/i;

describe('the first tips', () => {
  it.each([firstSteps, firstFlight])('name no key or mouse to a player with fingers', (tip) => {
    const { text, small } = tip(true);

    expect(`${text} ${small}`).not.toMatch(KEYBOARD_WORDS);
  });

  it.each([firstSteps, firstFlight])('name the keys to a player with a keyboard', (tip) => {
    const { text, small } = tip(false);

    expect(`${text} ${small}`).toMatch(KEYBOARD_WORDS);
  });
});

describe('the names on the touch keys', () => {
  it.each([
    ['walk', { rise: 'Jump', fly: 'Fly' }],
    ['fly', { rise: 'Up', sink: 'Down', fly: 'Walk' }],
    ['swim', { rise: 'Up', sink: 'Dive', fly: 'Fly' }],
  ])('say what each does now, in %s', (situation, labels) => {
    expect(padLabels(situation)).toMatchObject(labels);
  });
});
