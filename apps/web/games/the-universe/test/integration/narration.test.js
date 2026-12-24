// @vitest-environment happy-dom
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { createNarration, readingSeconds } from '../../src/hud/narration.js';

const LINE = 'Before the stars. Before time itself. There was nothing.';
let box;
let narration;

beforeEach(() => {
  vi.useFakeTimers();
  box = document.createElement('p');
  narration = createNarration(box, globalThis);
});

const isShown = () => box.classList.contains('told');

describe('the words of the narrator on the screen', () => {
  it('stay long enough to be read, and then go', () => {
    narration.show('Nothing', LINE);
    expect(box.textContent).toBe(`Nothing${LINE}`);

    vi.advanceTimersByTime(readingSeconds(LINE) * 1000 - 100);
    expect(isShown()).toBe(true);

    vi.advanceTimersByTime(200);
    expect(isShown()).toBe(false);
  });

  it('are not taken away by the timer of the line before', () => {
    narration.show('Nothing', LINE);
    vi.advanceTimersByTime(5000);
    narration.show('The dark age', LINE);
    vi.advanceTimersByTime(4000);

    expect(isShown()).toBe(true);
  });

  it('go at once when the player leaves the story', () => {
    narration.show('Nothing', LINE);
    narration.hide();

    expect(isShown()).toBe(false);
  });
});
