import { GALLOP_VIEW, BALAHA } from '../../data/gallop-run.js';
import { clamp, smoothstep } from '../../lib/math.js';
import { heroesOf, isOnTheWay, leadHero } from '../coop/heroes.js';
import { heroAboard } from './aboard.js';

const ARRIVING = new Set(['near', 'coming', 'rearing', 'waiting']);
// how far inside the screen's left the hero stays as the camera goes on ahead
const BEHIND = 24;

// as Balaha comes to a hero at the jetty's end, the camera goes on to where he will stand
function arrivalView(game, raft) {
  const hero = leadHero(game).x;
  if (!ARRIVING.has(game.gallop.horse.mode) || hero < raft.x - BALAHA.near) {
    return null;
  }

  return clamp(hero - BEHIND, raft.x - GALLOP_VIEW.arrive, raft.x - GALLOP_VIEW.stern);
}

const raftOf = ({ gallop, boats }) => gallop && boats.find((boat) => boat.run);

// the camera goes this far ahead of the raft to show the bank it comes to, but never so far that the
// hindmost hero is left behind
function bankView(game, raft) {
  const places = heroesOf(game)
    .filter(isOnTheWay)
    .map(({ x }) => x);

  return Math.min(...places.map((x) => x - BEHIND), raft.x + GALLOP_VIEW.landed);
}

// the raft, the rope and the horse all show, until the bank comes near
function sailingView(game, raft) {
  const astern = raft.x - GALLOP_VIEW.stern;
  const near = smoothstep(1 - (raft.mooring - raft.x) / GALLOP_VIEW.landing);

  return astern + (bankView(game, raft) - astern) * near;
}

export function gallopView(game) {
  const raft = raftOf(game);
  if (!raft || raft.x >= raft.mooring) {
    return null;
  }

  if (raft.sailing && heroAboard(game, raft)) {
    return sailingView(game, raft);
  }

  return arrivalView(game, raft);
}

// how far left the camera may look once the raft has landed
export function landingView(game) {
  const raft = raftOf(game);

  return raft && raft.x >= raft.mooring ? bankView(game, raft) : -Infinity;
}
