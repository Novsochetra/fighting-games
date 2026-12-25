import { describe, expect, it, vi } from 'vitest';
import { createStory } from '../../../src/hud/story.js';

const CAPTION = { scene: 'dark', title: ({ star }) => `Around ${star}`, text: 'The fire fades.' };
const names = { star: 'Ellon' };

function start() {
  const narration = { show: vi.fn(), hide: vi.fn() };
  const sound = { tell: vi.fn(), hush: vi.fn() };
  const story = createStory({ narration, soundNow: () => sound });

  return { narration, sound, story };
}

describe('the story of the beginning', () => {
  it('is silent for as long as the first line takes', () => {
    const { story } = start();
    expect(story.isSilent()).toBe(false);

    story.open();
    story.wait(7.4);
    expect(story.isSilent()).toBe(true);

    story.wait(0.2);
    expect(story.isSilent()).toBe(false);
  });

  it('shows and says a line', () => {
    const { narration, sound, story } = start();
    story.tell(CAPTION, { names, isPlaying: true, isSpoken: true });

    expect(narration.show).toHaveBeenCalledWith('Around Ellon', 'The fire fades.');
    expect(sound.tell).toHaveBeenCalledWith('dark', { isSpoken: true });
  });

  it('only shows a line while time is paused', () => {
    const { narration, sound, story } = start();
    story.tell(CAPTION, { names, isPlaying: false, isSpoken: true });

    expect(narration.show).toHaveBeenCalled();
    expect(sound.tell).not.toHaveBeenCalled();
  });

  it('stops the silence, the words and the voice as the player leaves', () => {
    const { narration, sound, story } = start();
    story.open();
    story.leave();

    expect(story.isSilent()).toBe(false);
    expect(narration.hide).toHaveBeenCalled();
    expect(sound.hush).toHaveBeenCalled();
  });

  it('goes on without sound', () => {
    const narration = { show: vi.fn(), hide: vi.fn() };
    const story = createStory({ narration, soundNow: () => undefined });
    story.tell(CAPTION, { names, isPlaying: true, isSpoken: true });
    story.leave();

    expect(narration.show).toHaveBeenCalled();
  });
});
