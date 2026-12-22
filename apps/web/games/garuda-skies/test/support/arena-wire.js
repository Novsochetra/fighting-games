import { seededRandom } from '../../src/lib/random.js';
import { NetMatch } from '../../src/online/net-match.js';
import { createBrain, thinkBot } from '../../src/sim/bots.js';
import { createMatch } from '../../src/sim/match.js';
import { flatLand } from './land.js';
import { STEP } from './pilots.js';

const LATENCY_MS = 50;
const SKIES_MS = 50;
const DOWN_GAP_MS = 1500;
const COUNTDOWN_MS = 4000;

const PILOTS = [
  { id: 1, name: 'Red Hawk', look: 0 },
  { id: 2, name: 'Jade Kite', look: 3 },
];

function openRoom(wire) {
  const startsAt = wire.time + COUNTDOWN_MS;

  return {
    maker: 1,
    phase: 'flying',
    pilots: [...PILOTS],
    tally: { 1: [0, 0], 2: [0, 0], 11: [0, 0] },
    settings: { map: 0, level: 2, seconds: 300, goal: 50 },
    startsAt,
    endsAt: startsAt + 300_000,
  };
}

const SERVES = {
  state: (wire, _from, { id, s }) => wire.states.set(id, s),

  event(wire, from, { to, ...event }) {
    const heardBy = wire.pages.filter((page) => (to ? page.owns(to) : page !== from));
    heardBy.forEach((page) => wire.post(page, event));
  },

  down(wire, _from, { id, by }) {
    if (wire.time - (wire.lastDown.get(id) ?? -Infinity) < DOWN_GAP_MS) {
      return;
    }

    const { tally } = wire.room;
    wire.lastDown.set(id, wire.time);
    tally[id][1] += 1;
    if (tally[by] && by !== id) {
      tally[by][0] += 1;
    }

    wire.tell({ type: 'down', id, by, tally });
  },
};

function createWire() {
  const wire = { time: 1_000_000, pages: [], mail: [], states: new Map(), lastDown: new Map() };
  wire.room = openRoom(wire);
  wire.post = (page, message) =>
    wire.mail.push({ page, due: wire.time + LATENCY_MS, text: JSON.stringify(message) });
  wire.tell = (message) => wire.pages.forEach((page) => wire.post(page, message));

  return wire;
}

function sendSkies(wire) {
  for (const page of wire.pages) {
    const others = [...wire.states].filter(([id]) => !page.owns(id));
    if (others.length) {
      wire.post(page, { type: 'skies', now: wire.time, s: Object.fromEntries(others) });
    }
  }

  wire.states.clear();
}

function receive(page, message) {
  if (message.type === 'room') {
    page.room.now = message.room;
    page.net.renew();
  } else {
    page.net.hear(message);
  }
}

function joinPage(wire, you) {
  const room = {
    you,
    now: structuredClone(wire.room),
    clock: { now: () => wire.time },

    say: (message) =>
      SERVES[message.type](
        wire,
        wire.pages.find((page) => page.you === you),
        JSON.parse(JSON.stringify(message)),
      ),
  };
  const terrain = flatLand();
  const net = new NetMatch({ room, world: 'tropical', terrain });
  const seats = net.makeSeats();
  const rules = { ...room.now.settings, countdown: 4 };
  const random = seededRandom(you);
  const match = createMatch({ terrain, seats, rules, random, link: net.link });
  net.join(match);
  const me = seats.find(({ id }) => id === you);
  me.brain = createBrain(0, random);

  const owns = (id) => (id > 10 ? wire.room.maker === you : id === you);

  return { you, room, net, match, me, owns, events: [] };
}

function deliver(wire) {
  const due = wire.mail.filter((letter) => letter.due <= wire.time);
  wire.mail = wire.mail.filter((letter) => letter.due > wire.time);
  due
    .filter(({ page }) => wire.pages.includes(page))
    .forEach(({ page, text }) => receive(page, JSON.parse(text)));
}

export function startNetMatch() {
  const wire = createWire();
  wire.pages = PILOTS.map(({ id }) => joinPage(wire, id));
  let untold = 0;

  function stepPage(page, flying) {
    const { match, me, net } = page;
    net.update(STEP);
    const command = flying && me.alive ? thinkBot(match, me, STEP) : undefined;
    match.step(STEP, command ?? { turn: 0, pitch: 0, burner: false });
    page.events.push(...match.drain());
  }

  function frame({ flying = true } = {}) {
    wire.time += STEP * 1000;
    deliver(wire);
    wire.pages.forEach((page) => stepPage(page, flying));
    untold += STEP * 1000;
    if (untold >= SKIES_MS) {
      untold = 0;
      sendSkies(wire);
    }
  }

  function leave(you) {
    const { room } = wire;
    wire.pages = wire.pages.filter((page) => page.you !== you);
    room.pilots = room.pilots.filter(({ id }) => id !== you);
    room.maker = room.pilots[0].id;
    delete room.tally[you];
    wire.tell({ type: 'room', room });
  }

  function settle() {
    wire.pages.forEach((page) => {
      page.match.missiles = [];
    });
    for (let i = 0; i < 6; i++) {
      wire.time += LATENCY_MS;
      deliver(wire);
    }
  }

  return { wire, frame, leave, settle };
}
