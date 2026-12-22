// `flight` is what an aircraft does in the air: metres and radians a second, seconds, points of
// hull. `pips` is the same said to the player, out of five. The order is the order online play
// sends, so a new aircraft goes last.
export const AIRCRAFT = [
  {
    id: 'hanuman',
    name: 'Hanuman',
    role: 'All-rounder',
    note: 'Twin tails, twin engines, no weak side.',
    pips: { speed: 3, turn: 3, hull: 4, boost: 3, reload: 3 },
    flight: { cruise: 215, burner: 160, turn: 0.86, climb: 0.74, roll: 4.8 },
    fight: { hull: 100, boost: 5, reload: 6, unseen: 1 },
  },
  {
    id: 'naga',
    name: 'Naga',
    role: 'Interceptor',
    note: 'One engine, delta wings, the fastest of all.',
    pips: { speed: 5, turn: 2, hull: 3, boost: 4, reload: 3 },
    flight: { cruise: 236, burner: 205, turn: 0.74, climb: 0.66, roll: 5 },
    fight: { hull: 88, boost: 6, reload: 6, unseen: 1 },
  },
  {
    id: 'rahu',
    name: 'Rahu',
    role: 'Stealth wing',
    note: 'A night-dark wing. Enemies need far longer to lock on.',
    pips: { speed: 3, turn: 2, hull: 5, boost: 2, reload: 2 },
    flight: { cruise: 212, burner: 140, turn: 0.78, climb: 0.66, roll: 4 },
    fight: { hull: 118, boost: 4.4, reload: 7, unseen: 2 },
  },
  {
    id: 'garuda',
    name: 'Garuda',
    role: 'Experimental',
    note: 'Forward-swept wings turn inside anyone. Thin skin.',
    pips: { speed: 4, turn: 5, hull: 2, boost: 3, reload: 3 },
    flight: { cruise: 220, burner: 170, turn: 1.02, climb: 0.86, roll: 5.8 },
    fight: { hull: 78, boost: 5, reload: 6, unseen: 1 },
  },
  {
    id: 'hongsa',
    name: 'Hongsa',
    role: 'Dogfighter',
    note: 'Canards and quick hands: missiles are back first.',
    pips: { speed: 3, turn: 4, hull: 3, boost: 3, reload: 5 },
    flight: { cruise: 214, burner: 158, turn: 0.94, climb: 0.8, roll: 5.4 },
    fight: { hull: 90, boost: 5, reload: 4.4, unseen: 1 },
  },
];
