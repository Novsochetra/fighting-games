import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { clockPlaque, formatClock, waveText } from '../../../src/render/hud/clock.js';
import { currentZone } from '../../../src/sim/stage/mission.js';
import { createPlayingGame } from '../../support/test-game.js';

describe('the clock on the HUD', () => {
  it('reads minutes and seconds with no label', () => {
    expect(formatClock(65 * 60)).toBe('1:05');
    expect(formatClock(754 * 60)).toBe('12:34');
  });

  it('sits in the middle of the screen and keeps its size as the minutes pass', () => {
    const early = clockPlaque('0:05');
    const late = clockPlaque('99:59');
    expect(early.x + early.width / 2).toBe(VIEW_WIDTH / 2);
    expect(late).toEqual(early);
  });
});

describe('the wave under the clock', () => {
  it('counts the waves of a zone the camera is locked on', () => {
    const game = createPlayingGame();
    game.arena = { left: 0, right: VIEW_WIDTH };
    game.stage.zoneIndex = 0;
    game.stage.waveIndex = 1;
    expect(waveText(game)).toBe(`WAVE 2/${currentZone(game).waves.length}`);
  });

  it('leaves out a wave of nobody, and says nothing in a zone with no other', () => {
    const game = createPlayingGame();
    const open = (theme, scene) => {
      game.missionIndex = MISSIONS.findIndex((mission) => mission.theme === theme);
      game.stage.zoneIndex = MISSIONS[game.missionIndex].zones.findIndex(
        (zone) => zone.scene === scene,
      );
      game.arena = { left: 0, right: VIEW_WIDTH };

      return currentZone(game).waves;
    };

    const fought = open('preahKhan', 'baray').filter(({ kinds }) => kinds.length > 0).length;
    game.stage.waveIndex = fought;
    expect(waveText(game)).toBe(`WAVE ${fought}/${fought}`);

    open('preahKhan', 'moat');
    game.stage.waveIndex = 0;
    expect(waveText(game)).toBe(null);
  });

  it('counts the waves before a boss who shares his zone, and goes quiet on his turn', () => {
    const game = createPlayingGame();
    game.missionIndex = MISSIONS.findIndex(({ theme }) => theme === 'banteaySreiDawn');
    game.stage.zoneIndex = MISSIONS[game.missionIndex].zones.length - 1;
    game.arena = { left: 0, right: VIEW_WIDTH };
    const texts = currentZone(game).waves.map((_, waveIndex) => {
      game.stage.waveIndex = waveIndex;

      return waveText(game);
    });

    expect(texts).toEqual(['WAVE 1/3', 'WAVE 2/3', 'WAVE 3/3', null]);
  });

  it('shows nothing on the open road', () => {
    const game = createPlayingGame();
    game.arena = null;
    expect(waveText(game)).toBe(null);
  });
});
