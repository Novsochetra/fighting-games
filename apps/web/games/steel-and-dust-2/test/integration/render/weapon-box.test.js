import { describe, expect, it } from 'vitest';
import { drawWeaponBox } from '../../../src/render/hud/weapon-box.js';
import { createLateView } from '../../support/late-images.js';
import { stampCalls } from '../../support/stamp-calls.js';
import { createPlayingGame, runTicks } from '../../support/test-game.js';

const HOOK = 'redstormHook.png';
const isHook = (src) => src.includes(HOOK);

function weaponBoxOf(hero) {
  const game = createPlayingGame({ settings: { hero } });
  runTicks(game, 2);
  const { view, images, log } = createLateView();

  return {
    game,
    images,
    view,

    draw() {
      log.length = 0;
      drawWeaponBox(view.painter, game, view);

      return [...log, ...stampCalls(view)];
    },
  };
}

const showsHook = (calls) => calls.some((call) => call.startsWith(`drawImage(img(${HOOK}`));
const boxStamps = (view) =>
  [...view.painter.stamps.cache.keys()].filter((key) => key.includes('weapon|'));

describe('the weapon box', () => {
  it("shows Red Storm's own painted hook, by its own name", () => {
    const { images, view, draw } = weaponBoxOf('redstorm');
    images.loadAll();
    expect(showsHook(draw())).toBe(true);
    expect(boxStamps(view)).toEqual([expect.stringContaining('weapon|Hook|')]);
  });

  it("shows Thunder Master's own painted staff, by its own name", () => {
    const { images, view, draw } = weaponBoxOf('thundermaster');
    images.loadAll();
    expect(draw().some((call) => call.includes('img(thundermasterStaff.png'))).toBe(true);
    expect(boxStamps(view)).toEqual([expect.stringContaining('weapon|Staff|')]);
  });

  it("shows Blue Tiger's own painted nunchaku, though he fights with bare-hand moves", () => {
    const { images, view, draw } = weaponBoxOf('bluetiger');
    images.loadAll();
    expect(draw().some((call) => call.includes('img(bluetigerNunchaku.png'))).toBe(true);
    expect(boxStamps(view)).toEqual([expect.stringContaining('weapon|Nunchaku|')]);
  });

  it("shows Night Viper's own painted swords", () => {
    const { images, view, draw } = weaponBoxOf('nightviper');
    images.loadAll();
    expect(draw().some((call) => call.includes('img(nightviperSwords.png'))).toBe(true);
    expect(boxStamps(view)).toEqual([expect.stringContaining('weapon|Twin Swords|')]);
  });

  it("shows Blossom Ronin's own painted sword, by its own name", () => {
    const { images, view, draw } = weaponBoxOf('blossomronin');
    images.loadAll();
    expect(draw().some((call) => call.includes('img(blossomroninSword.png'))).toBe(true);
    expect(boxStamps(view)).toEqual([expect.stringContaining('weapon|Nodachi|')]);
  });

  it('makes the box again once the hook has loaded', () => {
    const { images, view, draw } = weaponBoxOf('redstorm');
    images.loadWhere((src) => !isHook(src));
    expect(showsHook(draw())).toBe(false);
    expect(boxStamps(view)).toHaveLength(1);

    images.loadAll();
    expect(showsHook(draw())).toBe(true);
    expect(boxStamps(view)).toHaveLength(2);
  });

  it('shows every other hero the drawn weapon he holds, with no picture to wait for', () => {
    const { images, view, draw } = weaponBoxOf('moss');
    images.loadWhere((src) => !isHook(src));
    expect(showsHook(draw())).toBe(false);
    expect(boxStamps(view)).toEqual([expect.stringContaining('weapon|Sword|')]);
  });
});
