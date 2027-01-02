import { AFLOAT, outOfTime } from '../../bob.js';

// the boats of the chase, in the order they lie in: what is stood on and its picture go up and down
// together, so both take a boat's time from here
const BOATS = [
  ...['marketRaft', 'longboat', 'rowingBoat', 'cargoBoat', 'buoy'],
  ...['ship', 'mine', 'ram', 'log', 'lastRaft'],
];

export const bobOfBoat = (boat) => ({ bob: AFLOAT, bobAt: outOfTime(BOATS.indexOf(boat)) });

export const onBoat = (boat, decks) => decks.map((deck) => ({ ...deck, ...bobOfBoat(boat) }));
