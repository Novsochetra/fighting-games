import { afterEach, beforeEach, expect, it } from 'vitest';
import { openRoad, playFor, restorePage, stubPage, walkTo } from '../../support/score-road.js';
import { nodesOfKind } from '../../unit/audio/fake-audio-context.js';

// Bug: on an iPhone the page took some 35 MB more with every zone and never gave it back. Safari
// keeps a source that was started, with the whole song in it, until it has ended, and one that is
// disconnected as it is stopped never ends. Howler did so with every song it stopped, the score with
// the one it was cut off in, and the weather with its loops.
beforeEach(stubPage);

afterEach(restorePage);

const heldLoops = ({ context }) =>
  nodesOfKind(context, 'bufferSource').filter(
    ({ loop, starts, ended }) => loop && starts.length && !ended,
  );

const songsOf = ({ context }) => heldLoops({ context }).filter(({ loopStart }) => loopStart > 0);

it('holds only the song that plays, zone after zone, and no sound of the road on the title', async () => {
  const road = await openRoad((missions) => missions.findIndex(({ theme }) => theme === 'phnomDa'));
  road.game.mode = 'play';
  const held = [];
  for (const zoneIndex of [0, 1, 2, 3]) {
    walkTo(road, zoneIndex);
    await playFor(road, 6);
    held.push(songsOf(road).length);
  }

  expect(held).toEqual([3, 3, 3, 3]);
  expect(heldLoops(road).length).toBeGreaterThan(3);

  road.game.mode = 'title';
  await playFor(road, 3);
  expect(heldLoops(road)).toEqual([]);
});
