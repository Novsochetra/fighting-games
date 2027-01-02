import { lastOf } from '../../lib/lists.js';
import { MISSIONS, missionAt } from './index.js';

// the missions ready for players, by theme, in the order they are fought; the rest are still being
// made, and only the map tour opens them
export const RELEASED = [
  'phnomDa',
  'samborPreiKuk',
  'bengMealea',
  'neakPean',
  'preahKhan',
  'banteayChhmar',
  'phnomBanan',
  'banteaySreiDawn',
  'tonleSap',
  'taProhm',
  'phnomKulen',
];

const indexOfTheme = (theme) => MISSIONS.findIndex((mission) => mission.theme === theme);

let road = MISSIONS.map(({ index }) => index);

export function openReleasedRoad(themes = RELEASED) {
  road = themes.map(indexOfTheme);
}

export function openWholeRoad() {
  road = MISSIONS.map(({ index }) => index);
}

export const firstMission = () => road[0];
export const nextMission = (index) => road[road.indexOf(index) + 1];
export const isLastMission = (index) => index === lastOf(road);
export const isOnRoad = (index) => road.includes(index);
export const missionCount = () => road.length;

export const missionPlace = (index) => road.indexOf(index) + 1;
export const missionAtPlace = (place) => missionAt(road[place - 1]);
