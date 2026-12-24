import { describe, expect, it } from 'vitest';
import {
  captionsBetween,
  captionsFor,
  eraAt,
  paceAfter,
  startingPace,
} from '../../../src/sim/dawn-story.js';

const ofFirstStar = captionsFor({ isFirstStar: true });
const ofLaterStar = captionsFor({ isFirstStar: false });

describe('the captions of the story', () => {
  it('says each one once, as its time is passed', () => {
    const { time } = ofFirstStar[3];

    expect(captionsBetween(ofFirstStar, time - 1, time)).toEqual([ofFirstStar[3]]);
    expect(captionsBetween(ofFirstStar, time, time + 1)).toEqual([]);
  });

  it('starts at the explosion for a star visited later', () => {
    expect(ofLaterStar.map(({ era }) => era)).toEqual(['Dust and ash', 'Age of planets']);
  });

  it('names the age that time is in', () => {
    expect(eraAt(ofFirstStar, 1)).toBe('The big bang');
    expect(eraAt(ofFirstStar, 500)).toBe('Galaxies are born');
    expect(eraAt(ofFirstStar, 700)).toBe('Your galaxy forms');
  });
});

describe('the pace of the story', () => {
  it('slows down for a caption that asks for it', () => {
    expect(paceAfter({ speed: 16 }, { speed: 30, storySpeed: 30 })).toEqual({
      speed: 16,
      storySpeed: 16,
    });
  });

  it('slows down each time the universe starts over', () => {
    const galaxiesAreBorn = ofFirstStar.find(({ era }) => era === 'Galaxies are born');
    const start = startingPace(0.01);

    expect(paceAfter(galaxiesAreBorn, start).speed).toBeLessThan(start.speed);
  });

  it('is slower once there are planets to watch', () => {
    expect(startingPace(1000).speed).toBeLessThan(startingPace(999).speed);
  });

  it('leaves a pace the player has set', () => {
    expect(paceAfter({ speed: 16 }, { speed: 200, storySpeed: 30 }).speed).toBe(200);
  });

  it('goes on as it was after a caption with no pace', () => {
    expect(paceAfter({}, { speed: 30, storySpeed: 30 }).speed).toBe(30);
  });
});
