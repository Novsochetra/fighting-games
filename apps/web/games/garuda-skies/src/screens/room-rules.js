import { BOT_LEVELS } from '../data/rules.js';
import { WORLDS } from '../data/worlds.js';

const SEATS = 8;
const MINUTES = [2, 3, 4, 5, 8];

const wrapTo = (value, count) => (value + count) % count;

const nearestMinutes = (seconds) =>
  MINUTES.reduce((best, minutes) =>
    Math.abs(minutes * 60 - seconds) < Math.abs(best * 60 - seconds) ? minutes : best,
  );

export const roomRules = ({ map, bots, level, seconds }) => {
  const at = MINUTES.indexOf(nearestMinutes(seconds));

  return [
    {
      id: 'map',
      label: 'World',
      value: WORLDS[map % WORLDS.length].name.split(' ')[0],
      change: (by) => ({ map: wrapTo(map + by, WORLDS.length) }),
    },
    {
      id: 'bots',
      label: 'Bots',
      value: bots,
      change: (by) => ({ bots: wrapTo(bots + by, SEATS) }),
    },
    {
      id: 'level',
      label: 'Skill',
      value: BOT_LEVELS[level].name,
      change: (by) => ({ level: wrapTo(level + by, BOT_LEVELS.length) }),
    },
    {
      id: 'time',
      label: 'Minutes',
      value: MINUTES[at],
      change: (by) => ({ seconds: MINUTES[wrapTo(at + by, MINUTES.length)] * 60 }),
    },
  ];
};
