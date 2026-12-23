import { tileHash } from './tile-cells.js';

const NEAR = 92;

const isBy = (fighter, middle) => fighter.side === 'player' && Math.abs(fighter.x - middle) < NEAR;

// which picture a floating piece shows (`stirs`: how many of its frames, the last ones, are its
// rocking, and how many ticks each stands): it sways on a beat of its own till a hero's raft goes by,
// and rocks on the raft's waves for as long as that is near
export function stirredFrame({ art, left, top }, { tick, fighters = [] }) {
  const { frames, period, stirs } = art;
  const calm = frames.length - stirs.frames;
  if (fighters.some((fighter) => isBy(fighter, left + art.image.width / 2))) {
    return calm + (Math.floor((tick + left) / stirs.period) % stirs.frames);
  }

  return Math.floor((tick + (tileHash(left, top) % (period * calm))) / period) % calm;
}

export function drawStirring(context, { piece, look }) {
  const frame = piece.art.frames[stirredFrame(piece, look)];
  if (frame?.ready) {
    context.drawImage(frame.image, piece.left, piece.top);
  }
}
