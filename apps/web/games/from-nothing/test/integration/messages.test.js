// @vitest-environment happy-dom
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { createMessages } from '../../src/hud/messages.js';

const LONG_ENOUGH = 6000;
let box;
let messages;

const shown = () =>
  [...box.querySelectorAll('.message:not(.leaving) strong')].map((title) => title.textContent);
const countWords = (items) => ({ text: `${items.length} born`, small: items.join(', ') });

beforeEach(() => {
  vi.useFakeTimers();
  document.body.innerHTML = '<div id="toasts"></div>';
  box = document.getElementById('toasts');
  messages = createMessages(box, { setTimeout, clearTimeout });
});

afterEach(() => vi.useRealTimers());

describe('the stack of messages', () => {
  it('puts the newest on top, and lets the oldest go after three', () => {
    ['one', 'two', 'three', 'four'].forEach((text) => messages.show({ text }));

    expect(shown()).toEqual(['four', 'three', 'two']);
  });

  it('takes each message away after a while', () => {
    messages.show({ text: 'one', small: 'more', kind: 'life' });
    expect(box.querySelector('.message').dataset.kind).toBe('life');
    expect(box.querySelector('small').textContent).toBe('more');

    vi.advanceTimersByTime(LONG_ENOUGH);

    expect(box.children.length).toBe(0);
  });

  it('gathers many of one kind into one card, and begins afresh once that has left', () => {
    ['Julon', 'Gador'].forEach((star) => messages.gather('born', star, countWords));
    expect(shown()).toEqual(['2 born']);

    vi.advanceTimersByTime(LONG_ENOUGH);
    messages.gather('born', 'Zolix', countWords);

    expect(shown()).toEqual(['1 born']);
  });

  it('shows one flash at a time', () => {
    messages.flash('Sound off');
    messages.flash('Sound on');

    expect(shown()).toEqual(['Sound on']);
  });

  it('writes words as text, never as markup', () => {
    messages.show({ text: '<b>one</b>' });

    expect(shown()).toEqual(['<b>one</b>']);
  });
});
