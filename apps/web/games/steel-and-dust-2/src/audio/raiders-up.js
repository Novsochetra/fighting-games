import { isPosted } from '../sim/hazards/posts.js';

// the raiders the player can see and fight. One still hidden or up on his perch is not told of, or
// the sound would give the ambush away
export const raidersUp = ({ fighters }) =>
  fighters.filter(
    (fighter) =>
      fighter.side === 'enemy' && fighter.state !== 'ko' && !fighter.posted && !isPosted(fighter),
  ).length;
