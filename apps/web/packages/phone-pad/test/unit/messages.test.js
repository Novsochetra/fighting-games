import { describe, expect, it } from 'vitest';
import { isButtonName, isHeld, withButton } from '../../src/buttons.js';
import { readPadMessage } from '../../src/pad-message.js';
import { padSocketUrl } from '../../src/relay.js';

describe('pad buttons', () => {
  it('hold one bit for each button of the standard pad', () => {
    const held = withButton(withButton(0, 'a', true), 'start', true);

    expect(isHeld(held, 0)).toBe(true);
    expect(isHeld(held, 9)).toBe(true);
    expect(withButton(held, 'a', false)).toBe(1 << 9);
    expect(isButtonName('start')).toBe(true);
    expect(isButtonName('jump')).toBe(false);
  });
});

describe('a pad message on the direct link', () => {
  it('reads the buttons and their count', () => {
    expect(readPadMessage('{"held":3,"seq":4}')).toEqual({ held: 3, seq: 4 });
  });

  it('drops anything else', () => {
    expect(readPadMessage('{"held":-1,"seq":4}')).toBeNull();
    expect(readPadMessage('{"held":1}')).toBeNull();
    expect(readPadMessage('nope')).toBeNull();
  });
});

describe('the address of the relay', () => {
  it('is a secure socket for a secure live service', () => {
    expect(padSocketUrl('https://live.example.test', { role: 'phone', code: 'ABC DEF' })).toBe(
      'wss://live.example.test/api/pad?role=phone&code=ABC+DEF',
    );
  });

  it('is a plain socket for the live service on a dev Mac', () => {
    expect(padSocketUrl('http://192.168.1.20:8766', { role: 'host' })).toBe(
      'ws://192.168.1.20:8766/api/pad?role=host',
    );
  });
});
