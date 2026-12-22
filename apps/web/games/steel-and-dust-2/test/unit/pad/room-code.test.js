import { describe, expect, it } from 'vitest';
import { codeOfScan, isRoomCode, tidyCode } from '../../../src/pad/room-code.js';

const GAME = '/games/steel-and-dust-2/';

describe('a room’s code', () => {
  it('is read as a friend reads it out', () => {
    expect(tidyCode('ab cd-ef')).toBe('ABCDEF');
  });

  it('is six letters and digits that cannot be mistaken for each other', () => {
    expect(isRoomCode('XYZ234')).toBe(true);
    expect(isRoomCode('XYZ23')).toBe(false);
    expect(isRoomCode('0OIL1Z')).toBe(false);
  });
});

describe('the code a phone scans', () => {
  it('is the code in the link the computer shows', () => {
    expect(codeOfScan(`https://arcade.example${GAME}?code=XYZ234`, GAME)).toBe('XYZ234');
  });

  it('is read from the game’s page as the dev server and its Wi-Fi address name it too', () => {
    expect(codeOfScan(`http://192.168.1.20:8765${GAME}?code=xyz234`, GAME)).toBe('XYZ234');
    expect(codeOfScan(`http://192.168.1.20:8765${GAME}index.html?code=XYZ234`, GAME)).toBe(
      'XYZ234',
    );
  });

  it('is nothing from another game’s link, so the phone never joins the wrong room', () => {
    expect(codeOfScan('https://arcade.example/games/naga-eleven/?code=XYZ234', GAME)).toBeNull();
  });

  it('is nothing from a QR code that holds no room', () => {
    expect(codeOfScan(`https://arcade.example${GAME}`, GAME)).toBeNull();
    expect(codeOfScan(`https://arcade.example${GAME}?code=0OIL1Z`, GAME)).toBeNull();
    expect(codeOfScan('XYZ234', GAME)).toBeNull();
    expect(codeOfScan('WIFI:S:home;T:WPA;P:secret;;', GAME)).toBeNull();
  });
});
