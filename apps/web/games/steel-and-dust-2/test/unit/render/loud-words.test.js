import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { drawLoudText, loudWords } from '../../../src/render/hud/loud-words.js';
import { drawText } from '../../../src/render/text/draw-text.js';

const wordsOf = (name) =>
  loudWords({ missionIndex: MISSIONS.findIndex((mission) => mission.name === name) });

describe('the words of a combo, GO and the banners', () => {
  it('stand in a dark outline on the cream and orange skies of Preah Khan', () => {
    expect(wordsOf('Preah Khan').draw).toBe(drawLoudText);
  });

  it('stay as they were on a road that asks for nothing', () => {
    expect(wordsOf('Koh Ker').draw).toBe(drawText);
  });

  it('leave the purse and the combo clear of GO either way', () => {
    for (const { top, bar, goY } of [wordsOf('Preah Khan'), wordsOf('Koh Ker')]) {
      expect(goY).toBeGreaterThan(top + bar);
    }
  });
});
