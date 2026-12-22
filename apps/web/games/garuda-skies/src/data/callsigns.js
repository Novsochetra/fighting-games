// Players fly under a made-up callsign, never a typed one: nothing personal and nothing rude goes
// out to strangers.
const FIRST = [
  'Red',
  'Blue',
  'Gold',
  'Swift',
  'Storm',
  'River',
  'Jade',
  'Lotus',
  'Thunder',
  'Silver',
  'Monsoon',
  'Night',
];
const SECOND = [
  'Tiger',
  'Hawk',
  'Crane',
  'Naga',
  'Drake',
  'Heron',
  'Comet',
  'Kite',
  'Lion',
  'Falcon',
  'Rider',
  'Eagle',
];

export function makeCallsign(random = Math.random) {
  const pick = (words) => words[Math.floor(random() * words.length)];

  return `${pick(FIRST)} ${pick(SECOND)}`;
}
