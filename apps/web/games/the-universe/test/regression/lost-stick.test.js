// @vitest-environment happy-dom
import { describe, expect, it } from 'vitest';
import { EXPLORER } from '../../src/data/skins/explorer.js';
import { installTouch } from '../../src/input/touch.js';
import { phonePage } from '../support/phone-page.js';

const placeIn = (way) => EXPLORER.layouts[way].items.find(({ kind }) => kind === 'stick').at;

// a panel hides the pad, and a hidden pad measures 0 wide: turning the phone behind one sent the
// stick off the corner of the screen
describe('the stick of a phone turned while a panel hides the pad', () => {
  it('stands where the skin puts it', () => {
    document.body.innerHTML = '<div id="touch"></div>';
    const layer = document.getElementById('touch');
    const page = phonePage({ isUpright: true });
    installTouch({ window: page, layer, press() {}, release() {}, lean() {} });

    page.turn();

    const { style } = layer.querySelector('.pad-zone');
    const { x, y } = placeIn('landscape');
    expect(style.left).toContain(`${x * 100}%`);
    expect(style.top).toContain(`${y * 100}%`);
  });
});
