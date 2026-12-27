import { HIDE } from '../../data/ambush.js';
import { overlaps } from '../combat/boxes.js';
import { heroesOf, inFight } from '../coop/heroes.js';
import { currentZone } from '../stage/mission.js';
import { landFromCover, leapOut } from './cover-leap.js';
import { hiddenWaves } from './cover-waves.js';

// the covers on the road a raider may hide behind (covers-layout.js), each with the raider hiding
// behind it (`hider`), the wave that put him there (`claim`), the one leaping out of it (`leaper`)
// and when and how the last one left it (`flushed`)
const freshCover = ({ x, y, halfWidth, height, tuft = null, rise, crest }) => ({
  ...(rise && { rise }),
  ...(crest && { crest }),
  x,
  y,
  halfWidth,
  height,
  tuft,
  hider: null,
  claim: null,
  leaper: null,
  flushed: null,
  leapt: null,
});

export function coverBox({ x, y, halfWidth, height }) {
  return { x: x - halfWidth, y: y - height, width: halfWidth * 2, height };
}

// the cover standing nearest x, as a wave names its cover by where it stands
function coverAt(covers, x) {
  let best = null;

  for (const cover of covers) {
    if (!best || Math.abs(cover.x - x) < Math.abs(best.x - x)) {
      best = cover;
    }
  }

  return best;
}

// a wave that may hide at any of several covers (Koh Rong) picks one each play, so the player
// learns to watch them all; one with a single cover draws no chance and plays as it always did
const pickCover = (cover) =>
  Array.isArray(cover) ? cover[Math.floor(Math.random() * cover.length)] : cover;

function claimCover(covers, { kind, cover, tell, zone, wave }) {
  const spot = coverAt(covers, pickCover(cover));
  if (!spot || spot.hider || spot.leaper) {
    return false;
  }

  Object.assign(spot, {
    hider: { kind, tell, time: 0, ready: 0, alone: 0 },
    claim: { zone, wave },
  });

  return true;
}

// every hiding wave's raider is behind his cover from the start of the road, so his tell is seen
// from far off
export function createCovers(covers = [], zones = []) {
  const fresh = covers.map(freshCover);

  for (const hiding of hiddenWaves(zones)) {
    claimCover(fresh, hiding);
  }

  return fresh;
}

export function hideBehind(game, { kind, cover, tell }) {
  const { zoneIndex: zone, waveIndex: wave } = game.stage;

  return claimCover(game.covers ?? [], { kind, cover, tell, zone, wave });
}

export function coverTaken(game, x) {
  const { zoneIndex, waveIndex } = game.stage;
  const spots = [x].flat().map((at) => coverAt(game.covers ?? [], at));

  return spots.some((spot) => spot?.claim?.zone === zoneIndex && spot.claim.wave === waveIndex);
}

// a hidden raider whose wave has come stands in the zone as much as one on the road
const wavesCome = (game, { claim }) =>
  claim.zone === game.stage.zoneIndex && claim.wave <= game.stage.waveIndex;

export function hidersWaiting(game) {
  return (game.covers ?? []).filter((cover) => cover.hider && wavesCome(game, cover)).length;
}

export function strikeCoversIn(game, area) {
  for (const cover of game.covers ?? []) {
    if (cover.hider && overlaps(area, coverBox(cover))) {
      leapOut(game, cover, { dazed: true });
    }
  }
}

// while a raider who is met `alone` holds the road, those of the fights after him stay hidden
const waitsHisTurn = (game, cover) =>
  Boolean(currentZone(game)?.waves[game.stage.waveIndex]?.alone) && !wavesCome(game, cover);

const heroComes = (game, cover) =>
  !waitsHisTurn(game, cover) &&
  heroesOf(game).some((hero) => inFight(hero) && Math.abs(hero.x - cover.x) <= HIDE.reach);

// one may wait till the zone's name is off the screen (`afterName`)
const seesHim = (game, cover) =>
  heroComes(game, cover) && !(cover.hider.tell?.afterName && game.banner);

const leftAlone = (game, cover) =>
  wavesCome(game, cover) &&
  !game.stage.spawnQueue.length &&
  !game.fighters.some(
    (fighter) => fighter.side === 'enemy' && fighter.state !== 'ko' && !fighter.posted,
  );

function takeFright(game, cover) {
  const { hider } = cover;
  if (hider?.tell?.flees && !hider.fled) {
    hider.fled = true;
    cover.flushed = { tell: hider.tell, tick: game.tickCount };
  }
}

// a bird on a cover something great is coming down on does not wait for it
export function startleTells(game, { from, to }) {
  for (const cover of game.covers ?? []) {
    if (cover.x >= from && cover.x <= to) {
      takeFright(game, cover);
    }
  }
}

// once he has seen a hero come he gathers himself, and goes however far the hero has gone again;
// left alone in the zone he goes by himself. A tell that takes fright (`flees`: a bird on the
// cover) is off the moment he gathers himself, before he leaps
function wait(game, cover) {
  const { hider } = cover;

  hider.time++;
  hider.alone = leftAlone(game, cover) ? hider.alone + 1 : 0;
  if (hider.ready || seesHim(game, cover)) {
    hider.ready++;
  }

  if (hider.ready === 1) {
    takeFright(game, cover);
  }

  if (hider.ready >= HIDE.ready || hider.alone >= HIDE.alone) {
    leapOut(game, cover, { dazed: false });
  }
}

export function updateCovers(game) {
  for (const cover of game.covers ?? []) {
    if (cover.hider) {
      wait(game, cover);
    } else if (cover.leaper) {
      landFromCover(game, cover);
    }
  }
}
