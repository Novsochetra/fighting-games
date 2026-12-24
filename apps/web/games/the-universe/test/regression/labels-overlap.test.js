import { describe, expect, it } from 'vitest';
import { withoutOverlap } from '../../src/hud/place-labels.js';

const HERE = { x: 640, y: 337, text: 'You are here', isCentered: true, rank: -2 };
const NEWBORN = { x: 585, y: 340, text: 'Xesk (newborn)', isCentered: false, rank: 3 };
const FAR = { x: 100, y: 100, text: 'Vera', isCentered: false, rank: 5 };
const textsOf = (labels, options) =>
  withoutOverlap(labels, { most: 20, ...options }).map(({ text }) => text);

describe('names on the map', () => {
  it('never cover "You are here"', () => {
    expect(textsOf([NEWBORN, FAR, HERE])).toEqual(['You are here', 'Vera']);
  });

  it('keep off what is taken and off the edge, and stop at the most', () => {
    const taken = [{ left: 90, top: 90, width: 60, height: 40 }];

    expect(textsOf([FAR, NEWBORN], { taken })).toEqual(['Xesk (newborn)']);
    expect(textsOf([FAR, NEWBORN], { width: 620 })).toEqual(['Vera']);
    expect(textsOf([FAR, NEWBORN], { most: 1 })).toEqual(['Xesk (newborn)']);
  });
});
