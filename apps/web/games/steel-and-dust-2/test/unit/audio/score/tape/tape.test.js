import { describe, expect, it, vi } from 'vitest';
import { startReel, stopReel } from '../../../../../src/audio/score/tape/reel.js';
import {
  createTape,
  holdReels,
  playAnswer,
  plugTape,
  unplugTape,
} from '../../../../../src/audio/score/tape/tape.js';
import { SCORES } from '../../../../../src/data/scores/index.js';
import { Howler } from '../../../../../../../packages/howler/src/vendor/howler.js';
import { createFakeAudioContext, reaches } from '../../fake-audio-context.js';
import { endFades } from './fake-howler.js';

vi.mock('../../../../../../../packages/howler/src/vendor/howler.js', async () =>
  (await import('./fake-howler.js')).fakeHowler(),
);

const { fields, canal } = SCORES.phnomDa;

function openTape(sources = [fields, canal]) {
  const context = createFakeAudioContext({ state: 'running' });
  const audio = { context, score: { tape: createTape() } };
  holdReels(audio, sources);

  return { context, audio, tape: audio.score.tape };
}

describe('the tape', () => {
  it('plays inside the context of the game, through the desk of the score', () => {
    const { context, tape } = openTape();
    const desk = { bus: context.createGain() };
    desk.bus.connect(context.destination);
    plugTape(tape, desk);

    expect(Howler).toMatchObject({ ctx: context, state: 'running', autoSuspend: false });
    expect(reaches(Howler.masterGain, context.destination)).toBe(true);

    unplugTape(tape);
    expect(reaches(Howler.masterGain, desk.bus)).toBe(false);
    expect(reaches(Howler.masterGain, context.destination)).toBe(true);
    expect(tape.drain.gain.value).toBe(0);
  });

  it('loads a song once, and one set of answers for them all', () => {
    const { audio, tape } = openTape();
    const { reels, answers } = tape;
    holdReels(audio, [canal, fields]);

    expect(tape.reels).toEqual(reels);
    expect(tape.reels[0]).toBe(reels[0]);
    expect(tape.answers).toBe(answers);
  });

  it('lets a song go from memory only once it has faded', () => {
    const { audio, tape } = openTape();
    const [reel] = tape.reels;
    startReel(reel, 1);
    stopReel(reel);
    holdReels(audio, [canal]);
    expect(tape.reels).toHaveLength(2);

    endFades(reel);
    holdReels(audio, [canal]);
    expect(tape.reels.map(({ source }) => source)).toEqual([canal]);
    expect(reel.layers.every(({ howl }) => howl.unload.mock.calls.length === 1)).toBe(true);
  });

  it('answers a hit only once its clips are there', () => {
    const { tape } = openTape();
    const { howl, level } = tape.answers;
    playAnswer(createTape(), { clip: 'hit0', level: 1 });
    howl.isLoaded = false;
    playAnswer(tape, { clip: 'hit0', level: 1 });
    expect(howl.play).not.toHaveBeenCalled();

    howl.isLoaded = true;
    playAnswer(tape, { clip: 'hit0', level: 0.5 });
    expect(howl.play).toHaveBeenCalledWith('hit0');
    expect(howl.volume).toHaveBeenCalledWith(0.5 * level, howl.play.mock.results[0].value);
  });
});
