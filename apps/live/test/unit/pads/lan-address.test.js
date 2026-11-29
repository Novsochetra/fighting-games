import { describe, expect, it } from 'vitest';
import { findLanAddress, originOnLan, withLanOrigins } from '../../../src/pads/lan-address.js';

const ipv4 = (address, internal = false) => ({ family: 'IPv4', address, internal });

describe('the Mac’s Wi-Fi address', () => {
  it('is its private IPv4 address, past the loopback and a link-local one', () => {
    const interfaces = {
      lo0: [ipv4('127.0.0.1', true), { family: 'IPv6', address: '::1', internal: true }],
      en5: [ipv4('169.254.10.2')],
      en0: [ipv4('192.168.1.20')],
    };

    expect(findLanAddress(interfaces)).toBe('192.168.1.20');
    expect(findLanAddress({ lo0: [ipv4('127.0.0.1', true)] })).toBeNull();
  });

  it('stands in for localhost in a pad link, and nowhere else', () => {
    expect(originOnLan('http://localhost:8765', '192.168.1.20')).toBe('http://192.168.1.20:8765');
    expect(originOnLan('http://127.0.0.1:8765', '10.0.0.7')).toBe('http://10.0.0.7:8765');
    expect(originOnLan('https://www.khmerarcade.games', '10.0.0.7')).toBe(
      'https://www.khmerarcade.games',
    );
    expect(originOnLan('http://localhost:8765', null)).toBe('http://localhost:8765');
  });

  it('lets the pad page on it open sockets as the page on localhost may', () => {
    expect(withLanOrigins(['https://a.test', 'http://localhost:8765'], '10.0.0.7')).toEqual([
      'https://a.test',
      'http://localhost:8765',
      'http://10.0.0.7:8765',
    ]);
  });
});
