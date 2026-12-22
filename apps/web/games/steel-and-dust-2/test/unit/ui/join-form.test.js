// @vitest-environment happy-dom
import { describe, expect, it, vi } from 'vitest';
import { joinForm } from '../../../src/ui/phone/join-form.js';

function typeAndJoin(typed) {
  const join = vi.fn();
  const form = joinForm(document, { join, showRoom: vi.fn(), scan: null });
  form.querySelector('.phone-join-code').value = typed;
  form.dispatchEvent(new Event('submit', { cancelable: true }));

  return { join, input: form.querySelector('.phone-join-code') };
}

describe('the code a phone types in', () => {
  it('joins its room', () => {
    expect(typeAndJoin('xyz 234').join).toHaveBeenCalledWith('XYZ234');
  });

  it('is marked and joins nothing when it cannot be a code', () => {
    const { join, input } = typeAndJoin('0OIL1');

    expect(join).not.toHaveBeenCalled();
    expect(input.classList.contains('is-wrong')).toBe(true);
  });
});

describe('scanning the computer’s QR code instead', () => {
  it('is offered first on a phone with a camera, typing then second', () => {
    const form = joinForm(document, { join: vi.fn(), showRoom: vi.fn(), scan: vi.fn() });
    const buttons = [...form.querySelectorAll('button')].map((node) => node.className);

    expect(buttons[0]).toContain('phone-join-scan');
    expect(form.querySelector('.phone-join-scan').classList.contains('primary')).toBe(true);
    expect(form.querySelector('.phone-join-go').classList.contains('primary')).toBe(false);
    expect(form.querySelector('.phone-join-ask').textContent).toMatch(/^Or type/);
  });

  it('is not offered where there is no camera, and joining by code leads', () => {
    const form = joinForm(document, { join: vi.fn(), showRoom: vi.fn(), scan: null });

    expect(form.querySelector('.phone-join-scan')).toBeNull();
    expect(form.querySelector('.phone-join-go').classList.contains('primary')).toBe(true);
  });

  it('opens the camera, and shows what it says when it closes without a code', () => {
    const scan = vi.fn();
    const form = joinForm(document, { join: vi.fn(), showRoom: vi.fn(), scan });

    form.querySelector('.phone-join-scan').click();
    scan.mock.calls[0][0]('The camera is off');

    expect(form.querySelector('.phone-join-note').textContent).toBe('The camera is off');
  });
});
