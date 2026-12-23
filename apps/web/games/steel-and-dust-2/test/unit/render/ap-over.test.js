import { describe, expect, it } from 'vitest';
import { AP_COLORS } from '../../../src/art/ap-colors.js';
import { COLORS } from '../../../src/art/colors.js';
import { AP_ARRIVAL } from '../../../src/data/ap.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { drawApBehind } from '../../../src/render/fighters/ap-light.js';
import { bodyShare } from '../../../src/render/fighters/ap-look.js';
import { drawApOver } from '../../../src/render/fighters/ap-over.js';
import { createTintCache } from '../../../src/render/fighters/tint.js';
import { createPainter } from '../../../src/render/painter.js';
import { enemySpriteFrame } from '../../../src/sim/enemy-animation.js';
import { createRecordingContext } from '../../support/recording-canvas.js';

const sheet = { recordingId: () => 'sheet' };

function tintCanvas(width, height) {
  const { context } = createRecordingContext(null);

  return { width, height, getContext: () => context, recordingId: () => context.fillStyle };
}

const inMove = (id, moveTime, ai = { greeted: true }) => ({
  ...{ def: ENEMY_TYPES.ap, x: 200, y: 110, scale: 1.5, animTime: 0, facing: 1 },
  ...{ state: 'attack', move: ENEMY_MOVES[id], moveTime, ai },
});

const arrivingAt = (moveTime) => inMove('apArrives', moveTime);

function laidOver(fighter) {
  const { context } = createRecordingContext(null);
  const laid = [];
  const watched = new Proxy(context, {
    get: (target, name) =>
      name === 'drawImage'
        ? (image) =>
            laid.push({
              color: image.recordingId(),
              alpha: target.globalAlpha,
              isLight: target.globalCompositeOperation === 'lighter',
            })
        : target[name],
  });

  const { x, y, facing } = fighter;
  const at = { id: 'ap', frame: enemySpriteFrame(fighter), x, y, facing, size: 1.5 };
  const sheets = { images: { ap: sheet }, tints: createTintCache(tintCanvas) };
  drawApOver(createPainter(watched), { sheets, fighter, tickCount: 0, at });

  return laid;
}

const lineTicks = (id) => {
  const { frameAt, frameOrder, startup } = ENEMY_MOVES[id];
  const lines = { lightsOut: 8, falseLights: 4 }[id];
  const at = frameAt[frameOrder.indexOf(lines)];

  return Array.from({ length: startup - at - 1 }, (_, i) => at + i + 1);
};

describe('the Ap as she gathers out of her light', () => {
  it('has only light on her, less of it the more of her there is, and nothing dark', () => {
    let last = 1;
    for (let time = AP_ARRIVAL.hidden + 20; time < AP_ARRIVAL.solid; time += 4) {
      const fighter = arrivingAt(time);
      const laid = laidOver(fighter).filter(({ color }) => color !== AP_COLORS.line);
      expect(bodyShare(fighter)).toBeLessThan(1);
      expect(laid.length, `tick ${time}`).toBeGreaterThan(0);
      expect(laid.every(({ isLight, color }) => isLight && color === 'sheet')).toBe(true);
      expect(laid[0].alpha).toBeLessThan(last);
      last = laid[0].alpha;
    }
  });
});

describe('the jade of her second half', () => {
  const turned = (own) => ({ ...inMove('hairLash', 10, { greeted: true, turned: true }), ...own });
  const onHer = (fighter) => laidOver(fighter).filter(({ color }) => color !== AP_COLORS.line);

  it('is laid over her while no blow colors her', () => {
    expect(onHer(turned())[0]).toMatchObject({ alpha: 1, isLight: false });
  });

  // her flower and her eyes lay over the white of the flash, a small dirty square on her face
  it('leaves a flash of white all white', () => {
    expect(onHer(turned({ flashTime: 4 }))).toEqual([]);
    expect(onHer(turned({ frozen: 20 }))).toEqual([]);
  });

  it('has the gold of a blow she shrugs off laid over it', () => {
    const [jade, gold] = onHer(turned({ armorFlash: 4 }));
    expect(jade.color).not.toBe(COLORS.gold);
    expect(gold.color).toBe(COLORS.gold);
    expect(gold.alpha).toBeLessThan(1);
  });
});

describe('the lines that are left of her as she goes', () => {
  // laid on as she is drawn they were dark on the glow behind her
  it('are only ever added as light', () => {
    for (const id of ['lightsOut', 'falseLights']) {
      for (const time of lineTicks(id)) {
        const fighter = inMove(id, time);
        const { context } = createRecordingContext(null);
        drawApBehind(createPainter(context), { fighter, floor: 184, tickCount: 0, fx: null });
        expect(context.globalAlpha, `${id} ${time}`).toBe(0);

        const laid = laidOver(fighter);
        expect(laid.length, `${id} ${time}`).toBeGreaterThan(0);
        expect(laid.every(({ isLight }) => isLight)).toBe(true);
      }
    }
  });

  it('are over by the time she flares up again', () => {
    const { startup, active } = ENEMY_MOVES.lightsOut;
    const flaring = inMove('lightsOut', startup + active);
    expect(enemySpriteFrame(flaring)).toEqual(['lightsOut', 4]);
  });
});
