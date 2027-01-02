const WORDS = {
  up: 'fist up',
  lock: 'place is fixed',
  lands: 'lands',
  turns: 'gun up',
  smokes: 'smoke',
  runs: 'runs',
  tips: 'tank tips',
  first: 'first bomb leaves',
  jumps: 'jumps',
  gone: 'out of sight',
  falls: 'falls',
  sinks: 'kneels',
  wakes: 'gets up',
  reels: 'reels back',
  roar: 'roars',
  calm: 'calm',
  shakes: 'ground shakes',
  stands: 'stands up',
  named: 'name shows',
  bursts: 'shots',
};

const timesOf = (beats) =>
  Object.entries(beats).flatMap(([name, at]) => [at].flat().map((time) => [name, time]));

// the beats the acts of his move came to on the tick just played, in plain words
export function beatsPassed(boss, beatsOf) {
  const { acts, roused } = boss.duel;
  const moved = ({ age, last }) => (roused ? age - last : 1);

  return acts.flatMap((act) =>
    timesOf(beatsOf(act))
      .filter(([name, time]) => WORDS[name] && time <= act.last && time > act.last - moved(act))
      .map(([name]) => WORDS[name]),
  );
}
