import { COVE_DRESS } from './19-koh-rong-cove-dress.js';

export const THE_COVE = {
  boss: 'yutthka',
  // he waits on his deck facing the stern, over the hold's hatch, well clear of the lamp lift that
  // sets the heroes down on the stern castle, and does not walk in behind the heroes
  bossWaitsAt: 244,
  // and keeps to his main deck, off the quay before the door and the stern castle
  bossBounds: [120, 296],
  label: 'The Cove',
  scene: 'cove',
  tiles: 'kr-ship',
  dust: 'seaSpray',
  // as he turns two of his raiders come up out of the hold's hatch and from behind the cargo
  turnRaiders: [
    ['knife', 248],
    ['assassin', 160],
  ],
  // the decks stand 16 or more over the sea's line, so a band of hull shows above the water: the
  // stern castle +32, a step of 8 down to the main deck +16 (208 long, the hatch's well +8 in it),
  // and the quay at the road's own line
  ground: [
    [-300, 32],
    [96, 32],
    [96, 24],
    [104, 24],
    [104, 16],
    [232, 16],
    [232, 8],
    [264, 8],
    [264, 16],
    [312, 16],
    [312, 0],
    [384, 0],
  ],
  platforms: [
    { at: 184, width: 49, top: 56, kind: 'krSpar' },
    { at: 248, width: 34, top: 48, kind: 'krPallet' },
  ],
  dress: COVE_DRESS,
};
