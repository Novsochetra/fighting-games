import { describe, expect, it, vi } from 'vitest';
import { BOSS_ULT_COLORS } from '../../../../src/art/boss-colors.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawUnderDims } from '../../../../src/render/scene/front-dim.js';
import { LAND_AT, WAVE_AT } from '../../../../src/sim/ultimates/crew-timing.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const ZONES = [
  { left: 0, right: 400, scene: 'court' },
  { left: 400, right: 800, scene: 'terrace' },
];
const backdrop = { zoneScenes: { byName: { court: {}, terrace: { frontsDim: true } } } };

// a screen on a page, and the page's own second canvas with what is drawn on it
function pageScreen() {
  const apart = createRecordingContext(null);
  const second = { width: 768, height: 432, getContext: () => apart.context };
  const page = { createElement: () => second };
  const screen = createRecordingContext({ width: 768, height: 432, ownerDocument: page });

  return { screen, apart };
}

function sceneAt(cameraX, { loosing }) {
  const move = { bossUltimate: true, startup: 72, active: 20 };
  const boss = { kind: 'singha', state: loosing ? 'attack' : 'idle', move, moveTime: 10 };
  const game = { ultFreeze: 0, player: { state: 'idle' }, fighters: [boss] };

  return { game, backdrop, cameraX, mission: { zones: ZONES } };
}

function drawnWith(cameraX, change) {
  const { screen, apart } = pageScreen();
  const seen = [];
  drawUnderDims(
    createPainter(screen.context, null),
    () => {},
    sceneAt(cameraX, change),
    (front) => seen.push(front.context),
  );

  return { screen, apart, front: seen[0] };
}

describe('what hangs in front of a fight as an ultimate dims the world', () => {
  it('is drawn apart in a zone that asks, and takes the dim on its own pixels only', () => {
    const { screen, apart, front } = drawnWith(400, { loosing: true });

    expect(front).toBe(apart.context);
    expect(apart.log).toContain(`fillStyle=${BOSS_ULT_COLORS.singha.dim}`);
    expect(apart.log).toContain('globalCompositeOperation=source-atop');
    expect(screen.log.some((call) => call.startsWith('drawImage('))).toBe(true);
  });

  it("is not drawn at all in the pitch dark of a hero's ultimate", () => {
    const { screen } = pageScreen();
    const player = { state: 'ult', stateTime: LAND_AT };
    const game = { ultFreeze: 0, settings: { hero: 'breakspin' }, player, fighters: [player] };
    const draw = vi.fn();
    const painter = createPainter(screen.context, null);
    drawUnderDims(painter, () => {}, { ...sceneAt(400, {}), game }, draw);
    expect(draw).not.toHaveBeenCalled();

    player.stateTime = WAVE_AT;
    drawUnderDims(painter, () => {}, { ...sceneAt(0, {}), game }, draw);
    expect(draw).toHaveBeenCalledOnce();
  });

  it('is drawn straight on the screen with no ultimate, or in a zone that does not ask', () => {
    for (const [cameraX, loosing] of [
      [400, false],
      [0, true],
    ]) {
      const { screen, apart, front } = drawnWith(cameraX, { loosing });

      expect(front).toBe(screen.context);
      expect(apart.log).toEqual([]);
    }
  });
});
