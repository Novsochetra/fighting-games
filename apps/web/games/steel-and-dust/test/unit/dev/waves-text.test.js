import { describe, expect, it } from 'vitest';
import { wavesFromText, wavesToText } from '../../../dev/map-editor/src/waves-text.js';

const WAVES = [{ kinds: ['grunt', 'knife'] }, { kinds: ['jackal', 'jackal'], ambush: 'drop' }];

describe("a zone's waves typed as lines", () => {
  it('writes one wave a line, an ambush before its raiders', () => {
    expect(wavesToText(WAVES)).toBe('grunt, knife\ndrop: jackal, jackal');
    expect(wavesToText(undefined)).toBe('');
  });

  it('reads them back, leaving out blank lines and spaces', () => {
    expect(wavesFromText(' grunt ,knife\n\n drop : jackal,jackal \n')).toEqual(WAVES);
  });
});
