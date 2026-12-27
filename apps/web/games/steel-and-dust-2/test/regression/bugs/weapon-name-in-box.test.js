import { describe, expect, it } from 'vitest';
import { HEROES } from '../../../src/data/heroes.js';
import { WEAPON_IDS } from '../../../src/data/weapons/index.js';
import { WEAPON_BOX } from '../../../src/render/hud/top-bar.js';
import { drawWeaponBox } from '../../../src/render/hud/weapon-box.js';
import { createLateView } from '../../support/late-images.js';
import { createPlayingGame } from '../../support/test-game.js';

// px the painted frame takes at the right of the box
const FRAME = 3;

// a weapon just picked up is drawn part by part, so each text is laid on the screen by itself
function textEdges(hero, weaponId) {
  const game = createPlayingGame({ settings: { hero } });
  Object.assign(game, { weaponPopup: 60 });
  Object.assign(game.player, { weapon: { id: weaponId, durability: 1 } });
  const { view, log } = createLateView();
  log.length = 0;
  drawWeaponBox(view.painter, game, view);

  const texts = [...view.painter.stamps.cache].filter(([key]) => key.startsWith('text|'));

  return texts.flatMap(([, canvas]) => {
    const laid = `drawImage(${canvas.recordingId()},`;

    return log
      .filter((call) => call.startsWith(laid))
      .map((call) => {
        const [x, , width] = call.slice(laid.length).split(',').map(parseFloat);

        return x + width;
      });
  });
}

// Blue Tiger's "Nunchaku" ran over the frame of the weapon box and into the health bar
describe('the weapon box', () => {
  it.each(HEROES.map((hero) => [hero.name, hero]))("keeps %s's weapon inside", (_name, hero) => {
    for (const weaponId of hero.keepsWeapon ? [hero.weapon] : WEAPON_IDS) {
      const edges = textEdges(hero.id, weaponId);
      expect(edges.length, weaponId).toBeGreaterThan(0);
      expect(Math.max(...edges), weaponId).toBeLessThanOrEqual(WEAPON_BOX.width - FRAME);
    }
  });
});
