const SAILING = ['ship', 'deep', 'map', 'warp'];
const AT_HELM = ['ship', 'deep', 'map'];
const FROM_AFAR = 0.6;
const THROTTLE = 0.6;
const LOWEST_RATE = 0.72;
const HIGHEST_RATE = 1.15;

const SILENT = { idle: 0, burn: 0, rush: 0, hover: 0 };

// a gear lets go lower than it takes hold, so a speed that trembles does not kick again and again;
// a trip to a star slows at each edge of a system, and would leap three times without a rest
const GEARS = [
  { cue: 'surge', of: 'drive', takesAt: 0.44, letsGoAt: 0.3, rest: 0 },
  { cue: 'leap', of: 'rush', takesAt: 0.6, letsGoAt: 0.2, rest: 12 },
];

const limit = (amount) => Math.min(1, Math.max(0, amount));

function loudness({ mode, isShipShown }) {
  if (mode === 'flight') {
    return 1;
  }

  if (!SAILING.includes(mode) || !isShipShown) {
    return 0;
  }

  return mode === 'map' ? FROM_AFAR : 1;
}

export function engineLevels(scene) {
  const loud = loudness(scene);
  if (!loud) {
    return SILENT;
  }

  const [drive, rush, lift] = [scene.drive, scene.rush, scene.lift].map(limit);
  const boost = limit((drive - THROTTLE) / (1 - THROTTLE));

  return {
    idle: loud * 0.5 * (1 - 0.5 * drive),
    burn: loud * 0.7 * drive ** 1.2,
    rush: loud * 0.5 * Math.max(rush, 0.5 * boost),
    hover: loud * 0.55 * lift,
  };
}

// played faster the fire is thinner and fiercer, as a real engine is when it is pushed
const spunUp = (amount) => LOWEST_RATE + (HIGHEST_RATE - LOWEST_RATE) * limit(amount);

export const engineRates = ({ drive = 0, rush = 0 }) => ({
  burn: spunUp(drive),
  rush: spunUp(Math.max(rush, drive)),
});

function createGear({ cue, of, takesAt, letsGoAt, rest }) {
  const state = { isHeld: false, rested: Infinity };

  return {
    cue,

    takes(scene, dt) {
      const wasHeld = state.isHeld;
      state.isHeld = scene[of] >= (wasHeld ? letsGoAt : takesAt);
      state.rested += dt;

      return state.isHeld && !wasHeld && state.rested >= rest;
    },

    kick: () => (state.rested = 0),
  };
}

export function createGearbox() {
  const gears = GEARS.map(createGear);
  let was = null;

  return {
    shift(scene, dt) {
      const isAtHelm = AT_HELM.includes(was) && AT_HELM.includes(scene.mode);
      was = scene.mode;

      const kicking = gears.filter((gear) => gear.takes(scene, dt) && isAtHelm);
      kicking.forEach((gear) => gear.kick());

      return kicking.map(({ cue }) => cue);
    },
  };
}
