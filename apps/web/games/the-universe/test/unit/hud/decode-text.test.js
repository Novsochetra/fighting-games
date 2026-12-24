// @vitest-environment happy-dom
import { describe, expect, it } from 'vitest';
import { createDecoder, decoded } from '../../../src/hud/decode-text.js';

describe('a name that decodes', () => {
  it('shows its letters from the left and keeps its length and spaces', () => {
    const half = decoded('ELLON SYSTEM', 0.5, 3);

    expect(half).toHaveLength(12);
    expect(half.slice(0, 6)).toBe('ELLON ');
    expect(decoded('ELLON SYSTEM', 1, 3)).toBe('ELLON SYSTEM');
  });

  it('ends as the name, and tells a screen reader the name at once', () => {
    const element = document.createElement('h1');
    const show = createDecoder(element, { isStill: () => false });

    show('ROLATA', 0.01);
    expect(element.textContent).not.toBe('ROLATA');
    expect(element.getAttribute('aria-label')).toBe('ROLATA');

    show('ROLATA', 1);
    expect(element.textContent).toBe('ROLATA');
  });

  it('does not move for a player who asked for less motion', () => {
    const element = document.createElement('h1');
    createDecoder(element, { isStill: () => true })('ROLATA', 0.01);

    expect(element.textContent).toBe('ROLATA');
  });
});
