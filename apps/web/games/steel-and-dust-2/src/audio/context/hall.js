import { createImpulseResponse } from './impulse-response.js';

const SECONDS = 2.6;
const DECAY = 2.6;
const WET = 0.9;

// built on the first road that asks for it, so the others never pay for it
export function hallOf({ context, chain }) {
  if (chain.hall) {
    return chain.hall;
  }

  const room = context.createConvolver();
  room.buffer = createImpulseResponse(context, SECONDS, DECAY);
  const wet = context.createGain();
  wet.gain.value = WET;
  const blows = context.createGain();
  blows.gain.value = 0;

  chain.effectsBus.connect(blows);
  blows.connect(room);
  room.connect(wet);
  wet.connect(chain.master);
  chain.hall = { room, blows };

  return chain.hall;
}
