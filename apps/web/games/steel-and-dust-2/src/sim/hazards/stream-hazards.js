import { updateBatStream } from './bat-flurry.js';
import { pushWithStream } from './bat-push.js';
import { createBatStream } from './bat-stream.js';
import { bobDecks } from './bobbing-decks.js';
import { createBridgeBoats, updateBridgeBoats } from './bridge-boats.js';
import { createFires, updateFires } from './fires.js';
import { updateSmokeClouds } from './smoke-clouds.js';

// what comes with the river and with the bats' stream
export function createStreamHazards(mission) {
  return {
    batStream: createBatStream(mission),
    fires: createFires(mission.fires),
    smokeClouds: [],
    gongCalledAt: null,
    bobTick: null,
    ...createBridgeBoats(),
  };
}

export function updateStreamHazards(game) {
  bobDecks(game);
  updateBridgeBoats(game);
  updateBatStream(game);
  updateFires(game);
  updateSmokeClouds(game);
  pushWithStream(game);
}
