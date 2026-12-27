// Pictures of the real game, taken in headless Chrome through the map tour. The dev server must run.
//
//   node shoot.mjs screens --mission 24 [--zone 2] [--step 192] [--ticks 40] [--fight] --out <folder>
//   node shoot.mjs at      --mission 24 --x 1200,1500 [--ticks 40] --out <folder>
//   node shoot.mjs ride    --mission 24 --zone 1 [--shares 0.1,0.5,0.9] --out <folder>
//   node shoot.mjs sail    --mission 24 --zone 1 [--seconds 0,4,8,...] [--fight] --out <folder>
//   node shoot.mjs play    --mission 24 [--zone 2] [--every 120] [--max 20000] [--quick] --out <folder>
//   node shoot.mjs time    --mission 24 [--step 384] [--frames 60]   (ms a frame, drawn and simulated)
//
// `screens` clears the raiders unless --fight; `play` lets the autopilot play and keeps a picture
// every so many ticks. Pictures are the game's own 768 x 432 canvas. --port 9065, --hero moss,
// --partner ember for a game for two, the second Shade played by the autopilot's own rules in `play`.
import { begin } from './shoot-begin.mjs';
import { problems, stop } from './shoot-chrome.mjs';
import { flag, mode } from './shoot-options.mjs';
import { play, sail } from './shoot-plays.mjs';
import { ride, screens, takeSpots, time } from './shoot-spots.mjs';

const at = (mission) => {
  const spots = String(flag('x', '400')).split(',');

  return takeSpots(
    mission,
    spots.map((x) => ({ x: Number(x) })),
  );
};
const MODES = { screens, at, ride, sail, time, play };

try {
  const mission = Number(flag('mission', 24));
  const road = await begin(mission);
  console.log(JSON.stringify(road));
  await MODES[mode]?.(mission, road);

  if (problems.length) {
    console.log('PROBLEMS', [...new Set(problems)].slice(0, 20).join('\n'));
  }

  stop(0);
} catch (error) {
  console.error(error, problems);
  stop(1);
}
