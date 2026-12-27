import { lastOf } from '../../lib/lists.js';

export function blowList(blows, from) {
  return blows.reduce((list, blow) => {
    const start = list.length ? lastOf(list).end : from;
    list.push({ ...blow, start, strikeAt: start + blow.lead, end: start + blow.ticks });

    return list;
  }, []);
}

export const blowAt = (list, time) => list.find(({ start, end }) => time >= start && time < end);

export function blowFrame(list, time) {
  const { from, sprite, strikeAt } = blowAt(list, time);

  return time < strikeAt ? from : sprite;
}
