import { describe, expect, it } from 'vitest';
import {
  readCircle,
  readScene,
  readStateChange,
  readZone,
} from '../../../../src/dev/marks/read-mark-request.js';

const PLACE = { game: 'steel-and-dust-2', scene: 'phnomDa' };
const CIRCLE = { ...PLACE, zone: '2', box: [10, 20, 30, 40], words: ' roof floats ' };

describe('what the map tour asks of the scene checker', () => {
  it('is taken when every part of it is known', () => {
    expect(readScene(PLACE)).toEqual({ ok: true, value: PLACE });
    expect(readZone({ ...PLACE, zone: 'ride-3' }).value.zone).toBe('ride-3');
    expect(readStateChange({ ...PLACE, id: 'blur-48-112', state: 'fine' }).ok).toBe(true);
    expect(readCircle(CIRCLE).value.words).toBe('roof floats');
  });

  it.each([
    ['a scene that climbs out of its folder', readScene, { ...PLACE, scene: '../secrets' }],
    ['no body at all', readStateChange, null],
    ['a mark named like an option', readStateChange, { ...PLACE, id: '--help', state: 'fixed' }],
    ['a state no mark has', readStateChange, { ...PLACE, id: 'blur-1', state: 'gone' }],
    ['a zone named like an option', readZone, { ...PLACE, zone: '--all' }],
    ['a box of half pixels', readCircle, { ...CIRCLE, box: [1.5, 2, 3, 4] }],
    ['a circle with no words', readCircle, { ...CIRCLE, words: '  ' }],
  ])('is refused for %s', (_, read, body) => {
    expect(read(body)).toMatchObject({ ok: false, status: 400 });
  });
});
