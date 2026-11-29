// @vitest-environment happy-dom
import { describe, expect, it, vi } from 'vitest';
import { joinForm, tidyCode } from '../../../src/ui/phone/join-form.js';

function typeAndJoin(typed) {
  const join = vi.fn();
  const form = joinForm(document, { join, showRoom: vi.fn() });
  form.querySelector('.phone-join-code').value = typed;
  form.dispatchEvent(new Event('submit', { cancelable: true }));

  return { join, input: form.querySelector('.phone-join-code') };
}

describe('the code a phone types in', () => {
  it('is read as a friend reads it out', () => {
    expect(tidyCode('ab cd-ef')).toBe('ABCDEF');
  });

  it('joins its room', () => {
    expect(typeAndJoin('xyz 234').join).toHaveBeenCalledWith('XYZ234');
  });

  it('is marked and joins nothing when it cannot be a code', () => {
    const { join, input } = typeAndJoin('0OIL1');

    expect(join).not.toHaveBeenCalled();
    expect(input.classList.contains('is-wrong')).toBe(true);
  });
});
