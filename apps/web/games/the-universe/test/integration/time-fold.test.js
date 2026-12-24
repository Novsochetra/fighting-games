// @vitest-environment happy-dom
import { describe, expect, it } from 'vitest';
import { installTimeFold } from '../../src/hud/time-fold.js';

describe('the folded bar of time on a phone', () => {
  it('opens and folds again with one button', () => {
    document.body.innerHTML = '<button id="unfold" aria-expanded="false"></button>';
    const button = document.getElementById('unfold');
    installTimeFold(button);

    button.click();
    expect(document.body.classList.contains('unfolded')).toBe(true);
    expect(button.getAttribute('aria-expanded')).toBe('true');

    button.click();
    expect(document.body.classList.contains('unfolded')).toBe(false);
    expect(button.getAttribute('aria-expanded')).toBe('false');
  });
});
