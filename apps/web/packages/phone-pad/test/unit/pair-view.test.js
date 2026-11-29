// @vitest-environment happy-dom
import { describe, expect, it } from 'vitest';
import { renderPairView } from '../../src/pair-view.js';

const WORDS = {
  opening: 'Opening',
  scan: 'Scan',
  qrAlt: 'QR code',
  typeCode: 'Code',
  none: 'No phone',
  phone: (slot, way, lag) => `Phone ${slot} ${way}${lag ? ` ${lag.usual} ms` : ''}`,
  closed: (reason) => `Closed: ${reason}`,
};
const ROOM = {
  code: 'ABCDEF',
  link: 'https://www.khmerarcade.games/games/steel-and-dust/pad/?code=ABCDEF',
  qr: 'data:image/svg+xml;base64,PHN2Zy8+',
};

function render(state) {
  const root = document.createElement('div');
  renderPairView(root, state, WORDS);

  return root;
}

describe('the view that brings phones in', () => {
  it('shows the QR code as an image, the code and each phone', () => {
    const root = render({ status: 'open', room: ROOM, phones: [{ slot: 1, way: 'direct' }] });

    expect(root.querySelector('.phone-pair-qr').getAttribute('src')).toBe(ROOM.qr);
    expect(root.querySelector('.phone-pair-letters').textContent).toBe('ABCDEF');
    expect(root.querySelector('.phone-pair-phone.is-direct').textContent).toBe('Phone 1 direct');
  });

  it('shows each phone’s lag, and keeps the QR code as it is while only the phones change', () => {
    const root = render({ status: 'open', room: ROOM, phones: [] });
    const qr = root.querySelector('.phone-pair-qr');
    const lag = { usual: 4, worst: 9 };
    renderPairView(
      root,
      { status: 'open', room: ROOM, phones: [{ slot: 1, way: 'direct', lag }] },
      WORDS,
    );

    expect(root.querySelector('.phone-pair-qr')).toBe(qr);
    expect(root.querySelector('.phone-pair-phone').textContent).toBe('Phone 1 direct 4 ms');

    const next = { ...ROOM, code: 'GHIJKL' };
    renderPairView(root, { status: 'open', room: next, phones: [] }, WORDS);

    expect(root.querySelector('.phone-pair-letters').textContent).toBe('GHIJKL');
  });

  it('puts what the service sends in as text, never as markup', () => {
    const root = render({
      status: 'open',
      room: { ...ROOM, code: '<b>x</b>', link: '<img src=x>' },
      phones: [],
    });

    expect(root.querySelector('b')).toBeNull();
    expect(root.querySelectorAll('img')).toHaveLength(1);
    expect(root.querySelector('.phone-pair-none').textContent).toBe('No phone');
  });

  it('says it is opening, and why it closed', () => {
    expect(render(null).textContent).toBe('Opening');
    expect(render({ status: 'closed', reason: 'lost' }).textContent).toBe('Closed: lost');
  });
});
