import { readFileSync } from 'node:fs';
import path from 'node:path';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import {
  advanceTo,
  connectedNodes,
  createFakeBuffer,
  nodesOfKind,
  stubAudioContext,
} from '../../unit/audio/fake-audio-context.js';

const GAME = path.resolve(import.meta.dirname, '../../..');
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

async function openRoad(missionIndexOf) {
  vi.resetModules();
  const [{ createAudio }, { MISSIONS }, { createGame }, { resetRun }] = await Promise.all([
    import('../../../src/audio/index.js'),
    import('../../../src/data/missions/index.js'),
    import('../../../src/sim/create-game.js'),
    import('../../../src/sim/reset-run.js'),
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

async function playFor({ game, audio, context }, seconds) {
  for (let i = 0; i < seconds * 60; i++) {
    game.tickCount += 1;
    audio.update();
    advanceTo(context, context.currentTime + 1 / 60);
    await vi.advanceTimersByTimeAsync(1000 / 60);
  }
}

const loopsOf = (context) =>
  nodesOfKind(context, 'bufferSource').filter(
    ({ loop, loopStart, stops }) => loop && loopStart === 0.1 && !stops.length,
  );

beforeEach(() => {
  vi.useFakeTimers();
  vi.stubGlobal('XMLHttpRequest', FakeRequest);
  vi.stubGlobal('window', { location: { protocol: 'https:' } });
  vi.stubGlobal('Audio', function FakeAudio() {
    this.canPlayType = () => 'probably';
  });
});

afterEach(() => {
  vi.useRealTimers();
  vi.unstubAllGlobals();
});

const phnomDa = (missions) => missions.findIndex(({ theme }) => theme === 'phnomDa');
const samborPreiKuk = (missions) => missions.findIndex(({ theme }) => theme === 'samborPreiKuk');
const bengMealea = (missions) => missions.findIndex(({ theme }) => theme === 'bengMealea');

function walkTo({ game, zones }, zoneIndex) {
  game.stage.zoneIndex = zoneIndex;
  game.camera.x = zones[zoneIndex].left + 200;
}

const raider = () => ({ side: 'enemy', state: 'idle', hp: 9, maxHp: 9 });

// sixteen bars at so many beats a minute, and the tenth of a second in front of them
const endOf = (bpm) => 0.1 + (16 * 240) / bpm;

async function songAfter(road, change) {
  const before = new Set(loopsOf(road.context));
  change();
  await playFor(road, 6);
  const now = loopsOf(road.context);

  expect(now.some((loop) => before.has(loop))).toBe(false);
  expect(new Set(now.map(({ loopEnd }) => loopEnd)).size).toBe(1);

  return { layers: now.length, end: now[0].loopEnd };
}

const ROADS = [
  {
    name: 'Phnom Da',
    road: phnomDa,
    boss: 'yeak',
    layers: [3, 3, 3, 3, 3, 3, 2, 3, 1],
    beats: [108, 108, 118, 124, 96, 120, 100, 138, 88],
  },
  {
    name: 'Sambor Prei Kuk',
    road: samborPreiKuk,
    boss: 'singha',
    layers: [3, 3, 3, 3, 3, 3, 3, 2, 3, 1],
    beats: [112, 126, 100, 132, 116, 92, 136, 84, 148, 84],
  },
  {
    name: 'Beng Mealea',
    road: bengMealea,
    boss: 'ap',
    layers: [3, 3, 3, 3, 3, 2, 3, 1],
    beats: [116, 104, 120, 160, 88, 88, 144, 80],
  },
];

describe.each(ROADS)('the score of $name', ({ road: missionIndexOf, boss, layers, beats }) => {
  it('has a song of its own for every zone, the boss and the loot after', async () => {
    const road = await openRoad(missionIndexOf);
    await playFor(road, 1);
    expect(loopsOf(road.context)).toHaveLength(0);

    const { game, zones } = road;
    const songs = [await songAfter(road, () => Object.assign(game, { mode: 'play' }))];
    for (const zoneIndex of zones.keys().drop(1)) {
      songs.push(await songAfter(road, () => walkTo(road, zoneIndex)));
    }

    songs.push(
      await songAfter(road, () => {
        game.boss = { kind: boss, state: 'idle', entering: false, hp: 10, maxHp: 100 };
      }),
      await songAfter(road, () => Object.assign(game, { lootTime: 1 })),
    );

    expect(songs.map((song) => song.layers)).toEqual(layers);
    beats.forEach((bpm, i) => expect(songs[i].end).toBeCloseTo(endOf(bpm), 2));
  });
});

describe('a score', () => {
  it('changes song on the first beat of a bar', async () => {
    const road = await openRoad(phnomDa);
    await playFor(road, 1);
    road.game.mode = 'play';
    const start = road.context.currentTime;
    await playFor(road, 3);
    walkTo(road, 1);
    let changed = null;
    for (let i = 0; i < 300 && !changed; i++) {
      await playFor(road, 1 / 60);
      changed = loopsOf(road.context).length > 3 ? road.context.currentTime : null;
    }

    const bars = (changed - start) / (240 / 108);
    expect(bars).toBeGreaterThan(1.3);
    expect(Math.abs(bars - Math.round(bars))).toBeLessThan(0.02);
  });

  it('answers a hit on the next sixteenth', async () => {
    const road = await openRoad(phnomDa);
    road.game.mode = 'play';
    await playFor(road, 3);
    const before = road.context.nodes.length;
    road.game.fighters.push(raider());
    road.game.combo.count = 1;
    await playFor(road, 0.2);
    const answers = nodesOfKind({ nodes: road.context.nodes.slice(before) }, 'bufferSource').filter(
      ({ loop, starts }) => !loop && starts[0]?.[2] > 2.2 && starts[0][2] < 2.3,
    );

    expect(answers.map(({ starts }) => starts[0][1])).toEqual([0]);
  });

  it('leaves no node behind, however often the road is played', async () => {
    const road = await openRoad(phnomDa);
    const { game, context } = road;
    const playRoad = async () => {
      game.mode = 'play';
      for (const zoneIndex of [0, 1, 2]) {
        walkTo(road, zoneIndex);
        game.fighters = [game.player, raider(), raider()];
        await playFor(road, 4);
      }

      Object.assign(game, { mode: 'title', fighters: [game.player] });
      walkTo(road, 0);
      await playFor(road, 2);
      advanceTo(context, context.currentTime + 20);

      return connectedNodes(context);
    };

    const once = await playRoad();
    expect(loopsOf(context)).toHaveLength(0);
    await playRoad();
    const kinds = (await playRoad()).map(({ kind }) => kind);

    expect(kinds).toHaveLength(once.length);
  });

  it('leaves the other roads their songs', async () => {
    const road = await openRoad(() => 0);
    road.game.mode = 'play';
    await playFor(road, 2);

    expect(loopsOf(road.context)).toHaveLength(0);
    expect(nodesOfKind(road.context, 'oscillator').length).toBeGreaterThan(20);
  });
});
