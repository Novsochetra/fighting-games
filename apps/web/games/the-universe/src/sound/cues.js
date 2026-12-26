const HARD_FALL = -4;
const JUMP = 3;

const starts = (before, after, name) => !before[name] && after[name];
const ends = (before, after, name) => before[name] && !after[name];

const ARRIVAL_CUES = { warp: 'warp', map: 'open', flight: 'surge' };
const TRIP_CUES = {
  orbit: { ship: 'wake' },
  cosmic: { ship: 'wake' },
  ground: { ship: 'liftOff' },
  flight: { ground: 'touchDown' },
};

const travelCue = ({ mode: from }, { mode: to }) =>
  from === to ? null : (TRIP_CUES[from]?.[to] ?? ARRIVAL_CUES[to] ?? null);

function waterCue(before, after) {
  if (starts(before, after, 'isSwimming')) {
    return 'splashIn';
  }

  return ends(before, after, 'isUnder') || ends(before, after, 'isSwimming') ? 'splashOut' : null;
}

function bodyCue(before, after) {
  if (starts(before, after, 'isFlying')) {
    return 'ignite';
  }

  const isOnFoot = !after.isFlying && !after.isSwimming;
  if (isOnFoot && ends(before, after, 'isGrounded') && after.rise > JUMP) {
    return 'jump';
  }

  return isOnFoot && starts(before, after, 'isGrounded') && before.rise < HARD_FALL ? 'land' : null;
}

const STEPS = ['step1', 'step2', 'step3', 'step4'];

function limbCue(before, after) {
  const half = Math.floor(after.stride / Math.PI);
  if (half === Math.floor(before.stride / Math.PI) || after.pace < 0.5) {
    return null;
  }

  if (after.isSwimming) {
    return half % 2 ? 'stroke' : null;
  }

  return after.isGrounded && !after.isFlying ? STEPS[(half * 7) % STEPS.length] : null;
}

function screenCues(before, after) {
  const cues = [];

  if (before.isPlaying !== after.isPlaying) {
    cues.push(after.isPlaying ? 'play' : 'pause');
  }

  if (before.isLampOn !== after.isLampOn) {
    cues.push('lamp');
  }

  if (starts(before, after, 'isPanelOpen') || starts(before, after, 'isGuideOpen')) {
    cues.push('open');
  }

  if (ends(before, after, 'isPanelOpen') || ends(before, after, 'isGuideOpen')) {
    cues.push('close');
  }

  if (starts(before, after, 'isStudying')) {
    cues.push('scan');
  }

  return cues;
}

export function cuesBetween(before, after) {
  const isStillOnGround = before.mode === 'ground' && after.mode === 'ground';
  const moves = isStillOnGround
    ? [waterCue(before, after), bodyCue(before, after), limbCue(before, after)]
    : [travelCue(before, after)];

  return [...moves.filter(Boolean), ...screenCues(before, after)];
}
