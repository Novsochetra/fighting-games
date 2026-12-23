import { describe, expect, it } from 'vitest';
import { buildChain } from '../../../../src/audio/context/build-chain.js';
import { closeDesk, openDesk, steerDesk } from '../../../../src/audio/score/desk.js';
import { createFakeAudioContext, reaches } from '../fake-audio-context.js';

function openedDesk() {
  const context = createFakeAudioContext({ state: 'running' });
  const audio = { context, chain: buildChain(context) };

  return { audio, desk: openDesk(audio) };
}

const steer = (desk, more) => steerDesk(desk, { tone: 'clear', isStruck: false, now: 1, ...more });
const levelsOf = ({ param }) => param.events.map(([, value]) => value);

describe('the desk of a score', () => {
  it('plays through the music bus until it is closed', () => {
    const { audio, desk } = openedDesk();
    expect(reaches(desk.bus, audio.chain.musicBus)).toBe(true);

    closeDesk(desk);
    expect(reaches(desk.bus, audio.chain.musicBus)).toBe(false);
  });

  it('closes the top more the further away the music is', () => {
    const { desk } = openedDesk();
    ['danger', 'ultimate', 'away', 'clear'].forEach((tone) => steer(desk, { tone }));
    const [danger, ultimate, away, clear] = levelsOf(desk.tone);

    expect(danger).toBeLessThan(clear);
    expect(ultimate).toBeLessThan(danger);
    expect(away).toBeLessThan(ultimate);
  });

  it('dips under a heavy blow and comes back up', () => {
    const { desk } = openedDesk();
    steer(desk, { isStruck: true });
    steer(desk);
    const [dip, lift] = levelsOf(desk.level);

    expect(dip).toBeLessThan(1);
    expect(lift).toBe(1);
  });

  it('is turned only when something changes', () => {
    const { desk } = openedDesk();
    steer(desk);
    expect([...levelsOf(desk.tone), ...levelsOf(desk.level)]).toEqual([]);

    steer(desk, { tone: 'danger', isStruck: true });
    steer(desk, { tone: 'danger', isStruck: true });
    expect(levelsOf(desk.tone)).toHaveLength(1);
    expect(levelsOf(desk.level)).toHaveLength(1);
  });
});
