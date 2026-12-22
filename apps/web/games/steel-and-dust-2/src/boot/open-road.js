import { openReleasedRoad } from '../data/missions/road.js';

// the map tour's frame asks for every mission with `?missions=all`; players get the released ones
export function openRoad({ search }) {
  if (new URLSearchParams(search).get('missions') !== 'all') {
    openReleasedRoad();
  }
}
