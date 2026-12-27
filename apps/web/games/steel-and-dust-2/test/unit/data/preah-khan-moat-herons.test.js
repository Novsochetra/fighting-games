import { describe, expect, it } from 'vitest';
import { MOAT_AIR } from '../../../src/data/backdrops/preah-khan-moat-air.js';
import { MOAT_DRESS } from '../../../src/data/backdrops/preah-khan-moat-pieces.js';
import { LAKE_SPRITES } from '../../../src/data/lake-sprites.js';
import { layoutLandings } from '../../../src/data/missions/landings.js';
import { LILY_MOAT } from '../../../src/data/missions/specs/23-preah-khan-moat.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const ASSETS = new URL('../../../assets/backdrops/preah-khan/', import.meta.url);
const pictureOf = (name) => readPngAlpha(new URL(`${name}.png`, ASSETS));
const upTo = (count) => Array.from({ length: count }, (_, i) => i);
const FLOCK = MOAT_AIR.find(({ kind }) => kind === 'perchedFlock');

describe('the herons of the Lily Moat', () => {
  // Bug: the one on the post stood on the air right of it.
  it('has the one on the winch’s post stand on its wood', () => {
    const [near, far] = layoutLandings([LILY_MOAT], [{ left: 0 }]);
    const { file, anchorX, anchorY } = LAKE_SPRITES[far.kind];
    const post = readPngAlpha(new URL(`../../sprites/lake/${file}`, ASSETS));
    const [, bird] = FLOCK.birds;

    expect(near.kind).not.toBe(far.kind);
    expect(bird).toMatchObject({ y: far.y - anchorY, flip: true });

    for (const pose of new Set(bird.frames.slice(0, FLOCK.rests))) {
      const heron = pictureOf(`fx/${pose}`);
      const feet = upTo(heron.width).filter((x) => heron.alpha(x, heron.height - 1));
      const onAir = feet
        .map((x) => bird.x + heron.width - 1 - x - (far.x - anchorX))
        .filter((x) => !post.alpha(x, 0));

      expect(feet.length, pose).toBeGreaterThan(0);
      expect(onAir, pose).toEqual([]);
    }
  });

  // Bug: whoever started on the far quay met two of them in the same pose, one turned over.
  it('never has the two on the far quay in one pose', () => {
    const { frames, bolts } = MOAT_DRESS.heron;
    const own = frames.slice(0, bolts.rests).map((name) => name.slice('fx/'.length));
    const [first] = FLOCK.birds;

    expect(first.y).toBeGreaterThan(130);
    expect(bolts.rests).toBe(FLOCK.rests);
    expect(own.filter((pose, i) => pose === FLOCK.frames[i])).toEqual([]);
  });

  // Bug: most of the time the one on the post and one of those on the quay were the same picture.
  it('never has the one on the post sit as one on the quay does', () => {
    const [quay, post] = FLOCK.birds;
    const { frames, bolts } = MOAT_DRESS.heron;
    const own = post.frames.slice(0, FLOCK.rests);
    const others = [FLOCK.frames, frames.map((name) => name.slice('fx/'.length))].flatMap((all) =>
      all.slice(0, bolts.rests),
    );

    expect(post.x).toBeLessThan(quay.x);
    expect(post.frames).toHaveLength(FLOCK.frames.length);
    expect(new Set(own).size).toBeGreaterThan(1);
    expect(own.filter((pose) => others.includes(pose))).toEqual([]);
    expect(post.frames.slice(FLOCK.rests)).toEqual(FLOCK.frames.slice(FLOCK.rests));
  });
});
