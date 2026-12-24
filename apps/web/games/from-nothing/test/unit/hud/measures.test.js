import { describe, expect, it } from 'vitest';
import { degrees, farWords, spanWords } from '../../../src/hud/measures.js';

describe('measures in words', () => {
  it('tells heat in degrees Celsius', () => {
    expect(degrees(273.15)).toBe('0 °C');
  });

  it.each([
    [1, '150 light years'],
    [100, '15 thousand light years'],
    [20000, '3.0 million light years'],
  ])('tells a distance of %d', (distance, words) => {
    expect(farWords(distance)).toBe(words);
  });

  it.each([
    [-4, '0 million years'],
    [12.4, '12 million years'],
    [999.7, '1.0 billion years'],
    [2.5e6, '2.5 trillion years'],
  ])('tells a time of %d million years', (span, words) => {
    expect(spanWords(span)).toBe(words);
  });
});
