const TAKE_OFF_KICK = 16;
const PLUNGE = -7;

export const landedState = (surface) => ({
  fly: false,
  grounded: surface === 'ground',
  vy: surface === 'water' ? PLUNGE : 0,
});

export const switchedJetpack = ({ fly }) => ({ fly: !fly, vy: fly ? 0 : TAKE_OFF_KICK });
