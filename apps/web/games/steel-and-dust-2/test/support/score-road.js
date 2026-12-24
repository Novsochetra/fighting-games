import { readFileSync } from 'node:fs';
import path from 'node:path';
import { vi } from 'vitest';
import { advanceTo, createFakeBuffer, stubAudioContext } from '../unit/audio/fake-audio-context.js';

const GAME = path.resolve(import.meta.dirname, '../..');
const SECONDS = 36;

// the real howler.js, given files that are always there
class FakeRequest {
  open(_, url) {
    this.url = url;
  }

  send() {
    this.status = 200;
    this.response = readFileSync(path.join(GAME, this.url)).buffer;
    queueMicrotask(() => this.onload());
  }
}

export async function openRoad(missionIndexOf) {
  vi.resetModules();
  const [{ createAudio }, { MISSIONS }, { createGame }, { resetRun }] = await Promise.all([
    import('../../src/audio/index.js'),
    import('../../src/data/missions/index.js'),
    import('../../src/sim/create-game.js'),
    import('../../src/sim/reset-run.js'),
  ]);

  const contexts = stubAudioContext();

  const settings = { music: 60, sfx: 80, hero: 'ember', difficulty: 'normal' };
  const game = createGame({ settings, device: {}, records: {}, hintsSeen: {} });
  resetRun(game, missionIndexOf(MISSIONS));

  const audio = createAudio(game);
  audio.unlock();

  const [context] = contexts;
  // Howler takes a decoder of one argument for the kind that gives a promise
  context.decodeAudioData = async (_) => createFakeBuffer(2, SECONDS * 100, 100);

  return { game, audio, context, zones: MISSIONS[game.missionIndex].zones };
}

export async function playFor({ game, audio, context }, seconds) {
  for (let i = 0; i < seconds * 60; i++) {
    game.tickCount += 1;
    audio.update();
    advanceTo(context, context.currentTime + 1 / 60);
    await vi.advanceTimersByTimeAsync(1000 / 60);
  }
}

export function walkTo({ game, zones }, zoneIndex) {
  game.stage.zoneIndex = zoneIndex;
  game.camera.x = zones[zoneIndex].left + 200;
}

// what howler.js asks of the page it runs in
export function stubPage() {
  vi.useFakeTimers();
  vi.stubGlobal('XMLHttpRequest', FakeRequest);
  vi.stubGlobal('window', { location: { protocol: 'https:' } });
  vi.stubGlobal('Audio', function FakeAudio() {
    this.canPlayType = () => 'probably';
  });
}

export function restorePage() {
  vi.useRealTimers();
  vi.unstubAllGlobals();
}
