import { AP_ARRIVAL, AP_BEAD, AP_END } from '../../data/ap.js';
import { activeEnd } from '../../data/moves/define-move.js';
import { clamp, smoothstep } from '../../lib/math.js';
import { isOutOfReach } from '../../sim/combat/boxes.js';

// how her light looks now, null while it is out: `wide` and `tall` of the glow behind her, how strong
// it is (`alpha`), how many links of the ribbon show and how much of it falls on the court (`casts`).
// `warm` is how far it has gone to a lamp's gold as she yields, and `turned` how much of what is new
// about it in the second half of the fight shows; `drawn` is how far the ribbon is drawn out behind her, `back` how far behind her face the glow stands and `round` how much of the wide soft
// light lies about it. `body` is how much of herself is to be seen, in so many `steps`
const LIT = {
  ...{ wide: 46, tall: 46, alpha: 1, links: 12, casts: 1, warm: 0, body: 1 },
  ...{ drawn: 0, back: 0, round: 1, steps: 4 },
};
const STUB = 3;
const SHORT = { links: 6, within: 16, grows: 24 };
// she gathers in small steps, so many ticks each, and then her ribbon grows link by link
const GATHERS = { steps: 8, ticks: 4, ribbon: 24 };
const DARK = null;
// as big as one of the false lights: so she goes among them, and so she comes back
const HIDDEN = 20;
// she goes dark first and only then out of sight, in the last of the ticks before she is gone
const FADES = 9;
// and is whole again this fast
const COMES_BACK = 8;
const QUARTER = 0.25;
// of the ticks since she stopped: the ribbon is gone before her face is gold
const WARMS = [20, 60];
const SHORTENS = [20, 50];
// what is jade of her is gone before the first gold comes into her face, or the two would make it green
const PALES = [0, 10];

const breath = (boss) => Math.round(Math.sin(boss.animTime * 0.05) * 1.6);

const between = (time, [from, to]) => clamp((time - from) / (to - from), 0, 1);

const sized = (share, least = 0) => {
  const size = least + (LIT.wide - least) * share;

  return { wide: size, tall: size };
};

const DRAWN_OUT = { before: 6, after: 24 };

function drawnIn(move, time) {
  const comes = clamp((time - move.startup) / DRAWN_OUT.before + 1, 0, 1);
  const goes = clamp((time - activeEnd(move)) / DRAWN_OUT.after, 0, 1);

  return smoothstep(comes) * (1 - smoothstep(goes));
}

// it is drawn out behind her as she gathers, and comes round again while she climbs out
function divingLight(move, time) {
  const { startup, recovery } = move;
  const end = activeEnd(move);
  const drawnOut = smoothstep(time / startup) * (1 - smoothstep((time - end) / recovery));

  return {
    ...LIT,
    wide: LIT.wide + drawnOut * 8,
    tall: LIT.tall - drawnOut * 30,
    back: drawnOut * 18,
    streaks: time >= startup && time < end,
    round: 1 - drawnOut,
    drawn: drawnIn(move, time),
  };
}

// her ribbon is short till the last of her blows has fallen, so none of it lies across what is coming
function lashingLight(move, time) {
  const last = move.lashes[move.lashes.length - 1];
  const short = between(time, [0, SHORT.within]) * (1 - between(time, [last, last + SHORT.grows]));

  return { ...LIT, links: LIT.links - (LIT.links - SHORT.links) * short };
}

// the ribbon goes out before her face does
const fading = (startup, time) => ({
  links: LIT.links * (1 - between(time, [startup * 0.2, startup - FADES])),
  body: 1 - between(time, [startup - FADES, startup - 1]),
});

function goingOut({ startup, active }, time) {
  if (time < startup) {
    const left = 1 - time / startup;

    return { ...LIT, ...sized(left), ...fading(startup, time) };
  }

  const flare = clamp(1 - (time - startup - active) / 26, 0, 1);

  return { ...LIT, wide: LIT.wide + flare * 14, tall: LIT.tall + flare * 14 };
}

// she is out of sight before the lights scatter, and comes back a quarter at a time
function amongLights({ startup, active }, time) {
  if (time < startup) {
    const left = 1 - smoothstep(time / startup);

    return { ...LIT, ...sized(left, HIDDEN), ...fading(startup, time) };
  }

  const share = clamp((time - startup - active + 1) / COMES_BACK, 0, 1);
  const body = Math.ceil(share / QUARTER) * QUARTER;

  return { ...LIT, ...sized(body, HIDDEN), body };
}

// it draws in, then flares, and from then on there is more of it
function turning({ startup, active }, time) {
  if (time < startup) {
    return { ...LIT, ...sized(1 - 0.4 * smoothstep(time / startup)), isSame: true };
  }

  const flare = 1 - between(time, [startup + active / 2, startup + active + 20]);

  return { ...LIT, wide: LIT.wide + flare * 30, tall: LIT.tall + flare * 30 };
}

const flickering = (_move, time) => {
  const size = 24 + ((time >> 2) % 3 === 0 ? 4 : 0);

  return { ...LIT, wide: size, tall: size, alpha: 0.8, links: STUB };
};

// she gathers whole out of her light as she comes down out of the trees
function arriving({ startup }, time) {
  const { steps, ticks, ribbon } = GATHERS;
  const { solid } = AP_ARRIVAL;
  const left = Math.ceil((solid - time) / ticks);

  return {
    ...LIT,
    ...sized(smoothstep((time - startup) / 60), 14),
    body: clamp(1 - left / steps, 0, 1),
    links: LIT.links * between(time, [solid, solid + ribbon]),
    gathers: true,
    steps,
  };
}

const LOOKS = {
  arrival: arriving,

  swoop: divingLight,
  lash: lashingLight,
  kindle: goingOut,
  caught: flickering,
  found: flickering,
  falseLights: amongLights,
  turns: turning,
};

// her light turns to gold and draws in to the bead that goes home, as her strip draws her in with it
function endLight({ phase, time }) {
  if (phase !== 'bow' && phase !== 'shrink') {
    return DARK;
  }

  const age = phase === 'bow' ? time : AP_END.still + time;
  const left = 1 - smoothstep((age - AP_END.still) / AP_END.shrink);
  const warm = between(age, WARMS);

  return {
    ...LIT,
    ...sized(left, AP_BEAD.wide),
    links: 12 * (1 - between(age, SHORTENS)),
    casts: left,
    warm,
    jade: 1 - between(age, PALES),
  };
}

function movingLook({ move, moveTime }) {
  const time = Math.max(0, moveTime - 1);

  return LOOKS[move.beats]?.(move, time) ?? LIT;
}

const withTurn = (boss, look) => ({
  ...look,
  turned: boss.ai.turned && !look.isSame ? (look.jade ?? 1) : 0,
});

export function lookOf(boss) {
  if (boss.yielding) {
    const look = endLight(boss.yielding);

    return look && withTurn(boss, look);
  }

  const isUnmet = Boolean(boss.def.comesLate) && !boss.ai.greeted;
  if (isUnmet || isOutOfReach(boss)) {
    return DARK;
  }

  const look = boss.state === 'attack' && boss.move ? movingLook(boss) : LIT;
  const swell = breath(boss);

  return withTurn(boss, { ...look, wide: look.wide + swell, tall: look.tall + swell });
}

// in steps, as pixel art fades; the bead she ends as is the last frame of her strip, till it has
// lit the lamp
export function bodyShare(boss) {
  if (boss.yielding) {
    return boss.yielding.phase === 'rest' ? 0 : 1;
  }

  const { body, steps } = lookOf(boss) ?? { body: 0, steps: 1 };

  return Math.round(body * steps) / steps;
}
