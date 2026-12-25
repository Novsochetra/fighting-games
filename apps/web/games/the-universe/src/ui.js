import { clamp, lerp } from './sim/core.js';
import { ANIMAL, PLANT, STAGES, massOf, legsOf, plantTopt, AG, PG } from './sim/life.js';
import { SKIES, skyName } from './sim/weather.js';
import { DEFAULTS } from './sim/universe.js';
import { plantMeters } from './view/flora.js';
import { regions, nearest } from './sim/grid.js';
import {
  galaxyByKey,
  homeStar,
  starKind,
  starState,
  leftover,
  systemOf,
  skyOf,
  ZONE_NAMES,
} from './sim/galaxy.js';
import { Tape } from './tape.js';
import { closeTarget } from './hud/close-target.js';
import { createCommands } from './hud/commands.js';
import { createDecoder } from './hud/decode-text.js';
import { bornWords } from './hud/born-words.js';
import { installHoldButton } from './hud/hold-button.js';
import { createKeyGuide } from './hud/key-guide.js';
import { createMessages } from './hud/messages.js';
import { installTimeFold } from './hud/time-fold.js';
import { firstFlight, firstSteps } from './hud/first-steps.js';
import { padLabels } from './hud/pad-labels.js';
import { LOOK_KEYS } from './motion/look-keys.js';
import {
  arrivalWords,
  deathWords,
  familyWords,
  flightWords,
  placeWords,
  visitWords,
} from './hud/star-words.js';
import { isAlone } from './sim/star-fate.js';
import { dotOf } from './art/star-dots.js';
import { createKeyStrip } from './hud/key-strip.js';
import { createLiftGauge } from './hud/lift-gauge.js';
import { createNarration } from './hud/narration.js';
import { createStory } from './hud/story.js';
import { nextView } from './hud/next-view.js';
import { numberOfWorld, worldOfNumber } from './hud/worlds.js';
import { IN_SPACE, shortcutFor, situationOf } from './input/shortcuts.js';
import { createDoubleTap } from './motion/double-tap.js';
import { switchedJetpack } from './motion/jetpack.js';
import { LIGHT_YEARS } from './sim/scale.js';
import { degrees, farWords } from './hud/measures.js';
import { isToldAt } from './hud/told-events.js';
import { withoutOverlap } from './hud/place-labels.js';
import { SHIP } from './view/chart.js';
import { actionsFor, isWayBack } from './hud/inspect/actions.js';
import { aheadOf, isCovered } from './hud/inspect/ahead.js';
import { Inspector } from './hud/inspect/inspector.js';
import { nearList } from './hud/near-list.js';
import { createDarkroom } from './photo/darkroom.js';
import { PhotoMode } from './photo/photo-mode.js';
import { createPhotoSheet } from './photo/photo-sheet.js';
import { harborAmong } from './hud/inspect/harbor.js';
import { galaxyTarget, planetTarget, starTarget } from './hud/inspect/targets.js';
import { caveLabels } from './land/cave/way-marks.js';
import { KINDS } from './sim/plan.js';
import {
  captionAt,
  captionsBetween,
  captionsFor,
  isSpoken,
  isWatching,
  paceAfter,
  startingPace,
} from './sim/dawn-story.js';
import { eraText } from './sim/era-text.js';
import { eventsBetween, eventsOf } from './sim/galaxy-words.js';

const $ = (id) => document.getElementById(id);
const el = (tag, props = {}, ...kids) => {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(props)) {
    if (k === 'class') {
      e.className = v;
    } else if (k.startsWith('on')) {
      e.addEventListener(k.slice(2), v);
    } else if (k in e) {
      e[k] = v;
    } else {
      e.setAttribute(k, v);
    }
  }

  e.append(...kids.filter((k) => k != null));

  return e;
};
const BIRTH = 1000;
const ABOARD = ['ship', 'map'];
const UNDER_TIME_BAR = 104;
const MOST_NAMED_STARS = 18;
const SHIP_GOES_TO_MAP = 110;
const ABOVE_THE_GOAL = 52;
// a name behind one of these could not be read
const PLATES = '#where, #worlds > *, #acts > *, #hints, #zoom, #tools, #toasts > *, #levels, #time';
const ABOVE_THE_SHIP = 76;
const FARTHEST_SHIP_TRIP = 45;
const UNDER_THE_ACTIONS = 0.24;
const LABEL_NOTES = { new: 'newborn', forming: 'forming', dead: 'dead' };
const years = (t) =>
  t < 1000
    ? `${Math.floor(t)} million years`
    : t < 1e6
      ? `${(t / 1000).toFixed(t < 10000 ? 3 : t < 1e5 ? 2 : 1)} billion years`
      : `${(t / 1e6).toFixed(3)} trillion years`;
const paceOf = (v) => (v <= 0 ? 0 : 0.1 * Math.pow(20000, v / 100));
const paceBack = (s) => (100 * Math.log(s / 0.1)) / Math.log(20000);
const kilos = (m) =>
  m < 1
    ? `${Math.round(m * 1000)} g`
    : m < 1000
      ? `${m < 10 ? m.toFixed(1) : Math.round(m)} kg`
      : `${(m / 1000).toFixed(1)} tonnes`;

const PLANET = [
  ['water', 'Water', 0, 3, 0.01, (v) => `${v.toFixed(2)} × Earth`],
  [
    'co2',
    'Carbon dioxide',
    -5,
    1.7,
    0.01,
    (v) => {
      const x = 10 ** v;

      return x < 0.01 ? `${(x * 1e6).toFixed(0)} ppm` : `${x.toFixed(2)} bar`;
    },
    Math.log10,
    (v) => 10 ** v,
  ],
  ['o2', 'Oxygen', 0, 0.5, 0.005, (v) => `${v.toFixed(3)} bar`],
  ['dist', 'Distance from star', 0.25, 4, 0.01, (v) => `${v.toFixed(2)} × Earth`],
  ['mass', 'Mass and gravity', 0.08, 3.5, 0.01, (v) => `${v.toFixed(2)} × Earth`],
  ['tilt', 'Tilt (seasons)', 0, 90, 1, (v) => `${Math.round(v)}°`],
  ['day', 'Day length', 0.2, 20, 0.1, (v) => `${v.toFixed(1)} Earth days`],
  ['volcanism', 'Volcanoes', 0, 3, 0.05, (v) => `${v.toFixed(2)} ×`],
  ['tectonics', 'Moving continents', 0, 3, 0.05, (v) => `${v.toFixed(2)} ×`],
];
const RULES = [
  ['mutation', 'Speed of evolution', 0, 4, 0.1, (v) => `${v.toFixed(1)} ×`],
  ['lifeChance', 'Chance of life', 0, 8, 0.1, (v) => `${v.toFixed(1)} ×`],
  ['disasters', 'Natural disasters', 0, 6, 0.1, (v) => `${v.toFixed(1)} ×`],
  ['warm', 'Extra warmth', -60, 60, 1, (v) => `${v > 0 ? '+' : ''}${Math.round(v)} °C`],
];
const GENES = {
  animal: [
    ['size', 'Size', (v) => kilos(massOf(v))],
    ['legs', 'Legs', (v) => legsOf(v)],
    ['speed', 'Speed'],
    ['diet', 'Diet', (v) => (v > 0.65 ? 'Meat' : v < 0.35 ? 'Plants' : 'Both')],
    ['fur', 'Fur'],
    ['reach', 'Neck'],
    ['armor', 'Armor'],
    ['habitat', 'Home', (v) => (v > 0.5 ? 'Land' : 'Water')],
    ['wings', 'Wings', (v) => (v > 0.55 ? 'Flies' : v > 0.42 ? 'Glides' : 'None')],
    ['senses', 'Senses'],
    ['herd', 'Herding'],
    ['horns', 'Horns'],
    ['tail', 'Tail'],
    ['snout', 'Snout'],
    ['hue', 'Color'],
    ['pattern', 'Pattern'],
  ],
  plant: [
    [
      'height',
      'Height',
      (v) => {
        const m = plantMeters(v);

        return m < 1 ? `${Math.round(m * 100)} cm` : `${m.toFixed(1)} m`;
      },
    ],
    ['warmth', 'Best heat', (v) => degrees(plantTopt(v))],
    ['thirst', 'Thirst'],
    ['leaf', 'Leaf', (v) => (v < 0.34 ? 'Needle' : 'Broad')],
    ['thorns', 'Thorns'],
    ['habitat', 'Home', (v) => (v > 0.5 ? 'Land' : 'Water')],
    ['branching', 'Branches'],
    ['crown', 'Crown'],
    ['hue', 'Leaf color'],
    ['bloom', 'Flowers'],
  ],
};
const START = {
  animal: [0.55, 0.5, 0.45, 0.2, 0.3, 0.45, 0.15, 1, 0, 0.5, 0.08, 0.6, 0.4, 0.6, 0.5, 0.4],
  plant: [0.42, 0.55, 0.5, 0.6, 0.1, 0.3, 0.6, 0.6, 1, 0.6],
};
const VIEWS = [
  ['Behind', 9],
  ['From above', 55],
  ['High up', 260],
  ['Whole planet', 3000],
  ['Through my eyes', 0.6],
];
const TABS = ['Time', 'Planet', 'Weather', 'Life', 'Create', 'Universe', 'View'];

export class UI {
  constructor(game, send, state) {
    this.g = game;
    this.send = send;
    this.s = state;
    Object.assign(this, startingPace(0));
    this.playing = false;
    this.tab = 'Time';
    this.last = 0;
    this.faces = new Map();
    this.make = {
      kind: 'animal',
      animal: Float32Array.from(START.animal),
      plant: Float32Array.from(START.plant),
      name: '',
    };
    $('begin').onclick = () => this.begin();
    $('skip').onclick = () => this.begin(1500);
    $('alive').onclick = () => {
      this.richest = true;
      this.begin(4400);
    };
    $('play').onclick = () => this.setPlay(!this.playing);
    this.tape = new Tape($('track'), $('tip'), {
      state: () => ({
        now: this.g.T,
        off: this.off,
        first: this.first,
        known: Math.max(this.view?.t || 0, this.g.T),
        starBorn: BIRTH,
        starDies: this.end,
        marks: this.list || [],
      }),

      drag: (t) => this.drag(t),

      go: (t) => {
        this.dragging = false;
        this.travel(t - 0);
      },
    });
    game.onLost = (p) => {
      this.setPlay(false);
      this.pick(null);
      this.toast(
        'That world is gone',
        p ? `${p.name} is still out there` : 'Its star took every planet with it',
      );
    };
    game.onLeave = () => {
      this.setPlay(false);
      this.pick(null);
      this.worldKey = '';
      if (!this.roamed) {
        this.roamed = true;
        this.toast(
          'You are out in open space',
          'Fly anywhere. Click any star or galaxy to read about it and fly there',
        );
      }
    };
    game.onApproach = (star) => this.approach(star);
    game.onEnter = () => this.entered();
    game.onGalaxy = (q) => {
      if (game.mode !== 'map') {
        this.toast(`${q.name} galaxy`, game.chart.about(q));
      }
    };
    $('speed').oninput = (e) => {
      this.speed = paceOf(+e.target.value);
      this.pace();
    };
    $('prev').onclick = () => this.moment(-1);
    $('next').onclick = () => this.moment(1);
    $('act').onclick = () =>
      this.isInShip
        ? this.actInShip()
        : this.g.mode === 'map'
          ? this.go2()
          : this.g.mode === 'ground'
            ? this.g.takeOff()
            : this.land();
    $('fly').onclick = () => {
      const g = this.g;
      if (g.mode === 'orbit') {
        this.board();
      } else {
        this.toggleShip();
      }
    };
    $('newborn').onclick = () => this.newest();
    game.onHelm = () => this.inspector.close();
    game.onArrive = (i) => {
      const p = game.planets[i];
      if (!p) {
        return;
      }

      this.toast(
        `${p.name} is ahead`,
        p.age < 300
          ? `Only ${Math.round(p.age)} million years old`
          : p.stage
            ? STAGES[p.stage]
            : 'No life',
      );
    };
    $('zoom').onclick = (e) => {
      if (this.g.mode === 'ship' || this.g.mode === 'deep') {
        this.zoomShip(e.target.dataset.z === 'in' ? 0.65 : 1.5);
        return;
      }

      if (this.g.mode === 'map') {
        const z = e.target.dataset.z;
        const C = this.g.chart;
        if (z === 'in') {
          this.zoomMap(0.6);
        }

        if (z === 'out') {
          this.zoomMap(1.7);
        }

        if (z === 'view') {
          if (C.g.key !== C.here.g) {
            C.open(this.s.home, C.here);
          } else {
            C.setLevel('stars');
            C.select(C.here);
            C.want = 26;
          }
        }

        return;
      }

      const z = e.target.dataset.z;
      if (z === 'view') {
        this.nextView();
      } else if (z) {
        this.g.zoom(z === 'in' ? 0.62 : 1.6);
      }
    };
    $('levels').onclick = (e) => {
      const l = e.target.dataset.l;
      if (l) {
        this.zoomTo(l);
      }
    };
    $('open').onclick = () => this.toggle();
    this.setUpHud();
    for (const t of TABS) {
      $('tabs').append(
        el('button', {
          role: 'tab',
          textContent: t,

          onclick: () => {
            this.tab = t;
            this.draw();
          },
        }),
      );
    }

    game.onLanded = () => {
      this.pick(null);
      $('view').focus();
      if (this.taught) {
        return;
      }

      this.taught = true;
      this.teach(firstSteps);
    };
    this.input();
    this.pace();
    this.setPlay(false);
  }

  setUpHud() {
    const isStill = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
    this.commands = createCommands(this, $);
    this.showPlace = createDecoder($('place'), { isStill });
    installTimeFold($('unfold'));
    this.guide = createKeyGuide($('guide'));
    this.keyStrip = createKeyStrip($('hints'));
    this.liftGauge = createLiftGauge($('lift'));
    this.messages = createMessages($('toasts'), window);
    this.inspector = new Inspector({ ui: this, find: $ });
    this.story = createStory({
      narration: createNarration($('narration'), window),
      soundNow: () => this.sound,
    });
    this.isSpaceTwice = createDoubleTap(() => performance.now() / 1000);

    installHoldButton($('liftUp'), this.g.keys, 'KeyE');
    installHoldButton($('liftDown'), this.g.keys, 'KeyX');
    $('help').onclick = () => this.run('guide');
    $('sound').onclick = () => this.run('sound');
    $('camera').onclick = () => this.run('photo');
    this.setUpPhoto();
  }

  setUpPhoto() {
    const darkroom = createDarkroom();
    const sheet = createPhotoSheet({ find: $, window, asPng: darkroom.asPng });

    this.photo = new PhotoMode({
      game: this.g,
      find: $,
      body: document.body,
      darkroom,
      sheet,
      isPhone: matchMedia('(pointer: coarse)').matches,
      words: () => ({ place: this.placeName, era: $('age').textContent }),
      onOpen: () => this.clearForPhoto(),
    });
  }

  clearForPhoto() {
    this.g.keys.clear();
    this.toggle(false);
    this.pick(null);
    this.inspector.close();
    document.exitPointerLock?.();
  }

  get situation() {
    const { mode, ground, planets } = this.g;

    return situationOf({
      mode,
      ground,
      isBorn: Boolean(planets) && this.g.T >= BIRTH,
      isStarAlone: planets?.length === 0,
      isPhotoOpen: this.photo.isOpen,
    });
  }

  run(command, number) {
    this.commands[command]?.(number);
  }

  showSituation() {
    const { situation, g: game } = this;
    document.body.dataset.situation = situation;
    document.body.classList.toggle('aboard', ABOARD.includes(situation));
    this.keyStrip.show(situation);

    if (game.mode === 'ground') {
      this.liftGauge.show({ situation, ...game.heights() });
    } else {
      this.liftGauge.show({ situation: null });
    }
  }

  toggleFly() {
    const { ground, mode } = this.g;
    if (mode !== 'ground') {
      return;
    }

    Object.assign(ground, switchedJetpack(ground));
  }

  nextView() {
    this.look(nextView(VIEWS, this.g.view.want));
  }

  numberKey(world) {
    const number = numberOfWorld(this.g.planets, world);

    return number ? { 'data-key': number } : {};
  }

  goToNumber(number) {
    if (this.isListingStars) {
      const near = nearList(this)[number - 1];
      if (near) {
        this.sailTo(near.thing);
      }

      return;
    }

    const world = worldOfNumber(this.g.planets, number);
    if (world) {
      this.go(world.i);
    }
  }

  openTab(number) {
    if (TABS[number - 1]) {
      this.tab = TABS[number - 1];
      this.draw();
    }
  }

  changePace(times) {
    this.speed = clamp(this.speed * times, 0.1, 2000);
    this.pace();
  }

  useSound(sound) {
    this.sound = sound;
    this.showSound();
  }

  toggleSound() {
    this.setSound({ isOn: !this.sound.settings().isOn });
    this.messages.flash(this.sound.settings().isOn ? 'Sound on' : 'Sound off');
  }

  setSound(changes) {
    this.sound.set(changes);
    this.showSound();
    if (this.open && this.tab === 'View' && 'isOn' in changes) {
      this.draw(true);
    }
  }

  soundFields() {
    const { isOn, music, voice, effects } = this.sound.settings(),
      percent = (part) => `${Math.round(part * 100)}%`;

    return [
      el('h3', { textContent: 'Sound' }),
      this.flip('Sound on', isOn, (on) => this.setSound({ isOn: on })),
      this.slide('Music', music, 0, 1, 0.05, percent, null, (part) =>
        this.setSound({ music: part }),
      ),
      this.slide('Narrator', voice, 0, 1, 0.05, percent, null, (part) =>
        this.setSound({ voice: part }),
      ),
      this.slide('Effects', effects, 0, 1, 0.05, percent, null, (part) =>
        this.setSound({ effects: part }),
      ),
    ];
  }

  showSound() {
    $('sound').setAttribute('aria-pressed', String(this.sound.settings().isOn));
  }

  closeTop() {
    const target = closeTarget({
      hasCard: !!this.card,
      isPanelOpen: !!this.open,
      hasInfo: this.inspector.isOpen,
      mode: this.g.mode,
    });
    const close = {
      card: () => this.pick(null),
      panel: () => this.toggle(false),
      info: () => this.inspector.close(),
      map: () => this.comeToShip(),
    };

    close[target]?.();
  }

  begin(t = 0.01, focus) {
    document.body.classList.remove('void');

    this.s.started = true;
    const isFromNothing = t < BIRTH && !this.off;
    this.g.T = isFromNothing ? 0 : t;
    Object.assign(this, startingPace(t));
    this.pace();
    if (t >= BIRTH) {
      this.send({ type: 'goto', t, focus: Math.max(0, focus ?? 0) });
      this.jump = t > BIRTH + 5 ? { from: BIRTH, to: t } : null;
      if (focus >= 0) {
        this.wantFocus = focus;
      }
    }

    this.setPlay(t < BIRTH || !this.jump);
    if (isFromNothing) {
      this.story.open();
      this.tellStory(-1, 0);
    } else {
      this.story.leave();
    }

    $('view').focus();
  }

  setPlay(on) {
    this.playing = on;
    $('play').querySelector('span').textContent = on ? 'Pause' : 'Play';
    $('play').classList.toggle('playing', on);
    $('play').setAttribute('aria-label', on ? 'Pause time' : 'Play time');
  }

  pace() {
    $('speed').value = clamp(paceBack(this.speed), 0, 100);
    const s = this.speed;
    $('paceText').textContent = `${s < 10 ? s.toFixed(1) : Math.round(s)} million years/second`;
    if (this.tab === 'Time') {
      this.syncPace?.();
    }
  }

  get captions() {
    return captionsFor({ isFirstStar: !this.off });
  }

  get names() {
    const worlds = this.g.planets?.filter((planet) => !(planet.host >= 0)) ?? [];

    return {
      galaxy: `${this.g.voyage.gal?.name || 'your'} galaxy`,
      planets: worlds.length || this.s.cfg.planets,
      star: this.star?.name || 'a new star',
    };
  }

  tellStory(from, to) {
    for (const caption of captionsBetween(this.captions, from, to)) {
      this.tell(caption);
    }
  }

  tell(caption) {
    Object.assign(this, paceAfter(caption, this));
    this.pace();

    const { names, off, playing, speed, storySpeed } = this;
    this.story.tell(caption, {
      names,
      isPlaying: playing,
      isSpoken: isSpoken({ isFirstStar: !off, speed, storySpeed }),
    });
  }

  waitInSilence(dt) {
    this.story.wait(dt);

    if (!this.story.isSilent()) {
      this.g.T = this.last = this.first;
      this.tellStory(0, this.first);
    }
  }

  eraText() {
    const { mode, T: now, sun } = this.g;

    return eraText({
      isOnMap: mode === 'map' || mode === 'deep',
      showsGalaxy: Boolean(this.galaxyOnRibbon),
      isFirstStar: !this.off,
      now,
      captions: this.captions,
      planet: this.planet,
      starIsDead: this.dead,
      starSwell: sun?.swell ?? 0,
      starIsAlone: isAlone(this.s.cfg),
    });
  }

  get off() {
    return (this.s.star?.born || BIRTH) - BIRTH;
  }

  get first() {
    return this.g.mode === 'deep' ? BIRTH - this.off : this.off ? 700 : 0.01;
  }

  yr(t) {
    return years(t + this.off);
  }

  board() {
    if (this.g.T < BIRTH || !this.g.planets) {
      this.toast('Wait for the planets to form first');
      return;
    }

    if (this.g.board()) {
      this.sentFocus = -1;
      if (!this.flew) {
        this.flew = true;
        this.teach(firstFlight);
      }
    }
  }

  shutMap() {
    const g = this.g;
    this.inspector.close();
    this.messages.forget();
    g.closeMap();
    this.setPlay(false);
    this.worldKey = '';
    if (g.mode === 'deep') {
      return;
    }

    if (Math.floor(g.T) !== this.view?.t) {
      this.travel(g.T);
    }

    if (g.leftShip) {
      g.boardAgain();
    } else {
      g.board();
    }
  }

  zoomTo(level) {
    const { g: game } = this;
    this.hud = 0;
    if (level === 'ship') {
      this.comeToShip();
      return;
    }

    if (game.mode !== 'map') {
      this.openMap();
    }

    if (game.mode === 'map') {
      game.chart.setLevel(level);
    }
  }

  comeToShip(then = null) {
    if (this.g.mode !== 'map') {
      return;
    }

    this.inspector.close();
    this.g.chart.goToHere();
    this.onceAtShip = then;
  }

  closeMapOnArrival() {
    const { chart, mode } = this.g;
    if (mode !== 'map' || !chart.isComingToHere) {
      this.onceAtShip = null;
      return;
    }

    if (!chart.isAtHere) {
      return;
    }

    const then = this.onceAtShip;
    this.onceAtShip = null;
    this.shutMap();
    then?.();
  }

  toggleShip() {
    const { opt } = this.g;
    opt.ship = !opt.ship;
    this.hud = 0;
  }

  newest() {
    const now = this.g.T + this.off,
      C = this.g.chart;
    if (C.level !== 'stars') {
      C.setLevel('stars');
    }

    const fresh = C.stars
        .filter((q) => starState(q, now) === 'new' && q.id !== C.here.id && !isAlone(q))
        .sort((a, b) => b.born - a.born),
      soon = C.stars
        .filter((q) => starState(q, now) === 'forming' && !isAlone(q))
        .sort((a, b) => a.born - b.born),
      pick = fresh[0] || soon[0];
    if (!pick) {
      this.toast('No newborn planets near here', 'Press Play and watch for a pink cloud');
      return;
    }

    this.inspector.open(starTarget(pick));
  }

  look([name, d]) {
    this.g.setView(d);
    this.toast(name);
  }

  // close to the ship and far among the stars are two ends of one zoom
  zoomShip(times) {
    const { sail } = this.g;
    if (times > 1 && sail.want > SHIP_GOES_TO_MAP) {
      sail.want = SHIP_GOES_TO_MAP / 3;
      this.openMap();
      return;
    }

    sail.want *= times;
  }

  zoomMap(times) {
    const { chart } = this.g;
    if (times < 1 && chart.isCloseToHere) {
      this.comeToShip();
      return;
    }

    chart.zoom(times);
  }

  openMap() {
    if (this.g.mode !== 'deep' && (this.g.T < BIRTH || !this.g.planets || !this.g.camWorld)) {
      this.toast('Wait for the planets to form first');
      return;
    }

    this.keep();
    this.messages.forget();
    this.pick(null);
    this.toggle(false);
    this.inspector.close();
    this.speed = 25;
    this.pace();
    this.g.shift = this.off;
    this.g.chart.u.uNow.value = this.g.T + this.off;
    this.g.openMap(this.s.home);
    if (!this.mapped) {
      this.mapped = true;
      this.toast(
        'A star with a ring has planets',
        'A star with no ring shines alone. Zoom out to see the whole galaxy',
        { action: { label: 'Show me', run: () => this.showRingedStar() } },
      );
    }
  }

  showRingedStar() {
    const C = this.g.chart;
    C.setLevel('stars');

    const now = this.g.T + this.off;
    const star = C.stars.find(
      (q) => q.id !== C.here.id && !isAlone(q) && starState(q, now) === 'alive',
    );

    this.inspector.open(starTarget(star ?? C.here));
  }

  travelToGalaxy(galaxy) {
    const C = this.g.chart;
    if (C.level === 'universe') {
      C.selectGalaxy(galaxy);
      C.setLevel('galaxy');
    }

    C.setLevel('stars');
    const star = harborAmong(C.stars, { now: this.g.T + this.off, visited: this.s.systems });
    if (!star) {
      this.toast(`${galaxy.name} has no stars to visit yet`, 'Let time run, and come back later');
      return;
    }

    this.depart(star);
  }

  viewPlanet(index) {
    const planet = this.g.planets?.[index];
    if (!planet || planet.lost) {
      return;
    }

    if (this.g.mode === 'ground') {
      this.tab = 'Planet';
      this.toggle(true);
      return;
    }

    if (index !== this.g.focus) {
      this.go(index);
    }

    this.inspector.open(planetTarget(planet, this.s.star));
  }

  viewGalaxy(galaxy) {
    if (this.g.mode === 'map') {
      this.g.chart.setLevel('universe');
    }

    this.inspector.open(galaxyTarget(galaxy));
  }

  viewStar(star) {
    if (this.g.mode === 'map') {
      this.showStarsOf(star.g);
    }

    this.inspector.open(starTarget(star));
  }

  showStarsOf(galaxyKey) {
    const C = this.g.chart;
    if (galaxyKey !== C.g.key) {
      C.setLevel('universe');
      C.selectGalaxy(galaxyByKey(this.s.home, galaxyKey));
    }

    C.setLevel('stars');
  }

  keep() {
    if (this.passing) {
      return;
    }

    const n = (this.g.planets || []).filter((p) => p.stage > 0).length;
    this.s.systems[this.s.star.id] = {
      star: this.s.star,
      cfg: this.s.cfg,
      changes: this.s.changes,
      living: n,
      t: Math.floor(this.g.T + this.off),
    };
  }

  go2() {
    const C = this.g.chart;
    if (this.ahead) {
      actionsFor(this, this.ahead)[0].run();
    } else if (C.level === 'stars') {
      this.depart();
    } else if (C.level === 'galaxy') {
      C.setLevel('stars');
    } else {
      C.setLevel('galaxy');
    }

    this.hud = 0;
  }

  tally(cfg) {
    return familyWords(cfg);
  }

  depart(chosen = this.g.chart.sel) {
    const star = this.s.systems[chosen.id]?.star ?? chosen;
    if (isWayBack(this, star)) {
      this.comeToShip();
      return;
    }

    if (this.isShipTrip(star)) {
      this.comeToShip(() => {
        this.g.shipView.reset();
        this.sailTo(star);
      });
      return;
    }

    this.keep();
    this.messages.forget();
    this.passing = false;
    const old = this.s.systems[star.id],
      shift = star.born - BIRTH;
    let T = Math.round(this.g.T + this.off - shift);
    if (T <= BIRTH) {
      T = BIRTH + 1;
      this.toast(
        `${star.name} is still forming`,
        isAlone(star) ? 'You arrive as it lights up' : 'You arrive as its first planets are born',
      );
    }

    this.s.star = star;
    this.s.cfg = old?.cfg || systemOf(star) || this.s.home;
    this.g.spot = { cfg: this.s.home, star };
    this.s.changes = old?.changes || [];
    this.faces.clear();
    this.pick(null);
    this.toggle(false);
    const sky = skyOf(this.s.home, star);
    this.g.startWarp([sky.hue, sky.hue2]);
    this.warping = 0;
    this.g.T = T;
    this.last = T;
    this.asked = 0;
    this.wantFocus = undefined;
    this.richest = false;
    this.setPlay(false);
    this.send({ type: 'new', cfg: this.s.cfg, changes: this.s.changes });
    this.jump = { from: BIRTH, to: T };
    this.send({ type: 'goto', t: T, focus: 0 });
  }

  get isInShip() {
    return this.g.mode === 'ship' || this.g.mode === 'deep';
  }

  get isAtHelmOnMap() {
    const { chart, mode } = this.g;

    return mode === 'map' && chart.level === 'stars' && chart.sel?.id === SHIP;
  }

  actInShip() {
    const { sail } = this.g;
    if (sail.auto) {
      sail.auto = null;
    } else if (this.ahead) {
      actionsFor(this, this.ahead)[0].run();
    } else {
      this.land();
    }

    this.hud = 0;
  }

  isShipTrip(star) {
    const { adrift, voyage } = this.g;

    return (
      star.g === voyage.gal.key &&
      voyage.awayFrom(adrift ? voyage.at : voyage.star, star) < FARTHEST_SHIP_TRIP
    );
  }

  sailTo(q) {
    const g = this.g;
    if (g.mode !== 'ship' && g.mode !== 'deep') {
      return;
    }

    g.sail.auto = q.R ? { gal: q, t: 0 } : { star: q, t: 0 };
    this.hud = 0;
  }

  approach(found) {
    const g = this.g,
      star = this.s.systems[found.id]?.star ?? found,
      now = g.T + this.off;
    this.keep();
    this.messages.forget();
    this.passing = true;
    const old = this.s.systems[star.id],
      T = Math.round(now - star.born + BIRTH);
    this.s.star = star;
    this.s.cfg = old?.cfg || systemOf(star) || this.s.home;
    this.s.changes = old?.changes || [];
    g.spot = { cfg: this.s.home, star };
    g.T = T;
    this.last = T;
    g.shift = this.off;
    g.voyage.load(this.s.home, star);
    this.faces.clear();
    this.pick(null);
    this.asked = 0;
    this.wantFocus = undefined;
    this.richest = false;
    const to = Math.max(BIRTH + 1, T);
    this.send({ type: 'new', cfg: this.s.cfg, changes: this.s.changes });
    this.jump = { from: BIRTH, to };
    this.send({ type: 'goto', t: to, focus: 0 });
  }

  entered() {
    const g = this.g,
      t = Math.floor(g.T),
      sky = g.skyDef;
    this.passing = false;
    this.setPlay(false);
    this.last = g.T;
    this.worldKey = '';
    this.sentFocus = -1;
    if (this.view?.t !== t && !(this.jump && this.jump.to === t)) {
      this.travel(t);
    }

    this.keep();
    this.worlds();
    this.marks();
    this.toast(
      `${this.s.star.name}`,
      `${this.end && g.T > this.end ? leftover(this.s.star) : `${starKind(this.s.star)}, ${this.tally(this.s.cfg)}`}. You are in ${sky.inside ? `the ${sky.inside}` : ZONE_NAMES[sky.zone]}`,
    );
  }

  arrive() {
    this.warping = undefined;
    this.g.endWarp();
    const n = this.g.planets.filter((p) => p.stage > 0).length;
    this.keep();
    const sky = this.g.skyDef;
    this.toast(
      `${starKind(this.s.star)}: ${this.s.star.name}`,
      `${arrivalWords(this.s.cfg, n)}. You are in ${sky.inside ? `the ${sky.inside}` : ZONE_NAMES[sky.zone]}`,
    );
    this.worldKey = '';
    this.worlds();
  }

  get focus() {
    return this.g.focus;
  }

  get planet() {
    return this.g.planets?.[this.focus];
  }

  drag(t) {
    this.dragging = true;
    this.story.leave();
    const g = this.g;
    g.T = Math.max(this.first, t);
    this.last = g.T;
    if (g.mode === 'deep') {
      g.T = this.last = Math.max(BIRTH - this.off, t);
      return;
    }

    if (g.mode === 'map') {
      g.T = Math.max(BIRTH, g.T);
      return;
    }

    const now = performance.now();
    if (g.T >= BIRTH && now - (this.dragged || 0) > 110) {
      this.dragged = now;
      this.send({ type: 'goto', t: g.T, focus: Math.max(0, g.focus) });
    }
  }

  travel(t) {
    this.story.leave();
    if (this.g.mode === 'deep') {
      this.g.T = this.last = Math.max(BIRTH - this.off, Math.round(t));
      return;
    }

    t = Math.max(this.first, Math.round(t));
    if (this.g.mode === 'map') {
      this.g.T = Math.max(BIRTH, t);
      this.last = this.g.T;
      return;
    }

    const back = t < this.g.T;
    this.g.T = t;
    this.last = t;
    if (t >= BIRTH) {
      if (Math.abs(t - (this.view?.t ?? BIRTH)) > 30 || back) {
        this.jump = {
          from: back ? Math.max(BIRTH, Math.floor(t / 50) * 50) : (this.view?.t ?? BIRTH),
          to: t,
        };
      }

      this.send({ type: 'goto', t, focus: Math.max(0, this.focus) });
    } else {
      this.jump = null;
    }

    this.refresh();
  }

  tellMoment(time) {
    const caption = captionAt(this.captions, time);

    if (caption && !this.galaxyOnRibbon) {
      this.tell(caption);
    }
  }

  moment(dir) {
    if (dir > 0 && this.story.isSilent()) {
      this.waitInSilence(Infinity);
      return;
    }

    const T = Math.floor(this.g.T),
      list = this.galaxyOnRibbon
        ? this.lifeOf(this.galaxyOnRibbon).map((event) => event.t + 1)
        : [
            ...this.captions.map(({ time }) => time).filter((time) => time > 0),
            ...(this.view?.events || [])
              .filter((e) => this.focus < 0 || e.planet === this.focus || e.planet < 0)
              .map((e) => e.t + 1),
            ...(this.end ? [this.end + 1] : []),
            ...this.s.changes.map((c) => c.t),
          ];
    const next =
      dir > 0
        ? Math.min(...list.filter((t) => t > T + 0.5))
        : Math.max(...list.filter((t) => t < T - 0.5));
    if (Number.isFinite(next)) {
      this.travel(next);
      this.tellMoment(next);
    } else if (dir > 0) {
      this.travel(this.g.T + 200);
    }
  }

  change(c) {
    if (this.g.T < BIRTH) {
      this.toast('Wait for the planets to form first');
      return;
    }

    const t = Math.floor(this.g.T),
      n = { id: this.s.changes.reduce((a, b) => Math.max(a, b.id), 0) + 1, t, ...c };
    const list = this.s.changes.filter(
      (o) =>
        !(
          o.t === t &&
          ((c.set && o.set === c.set && o.planet === c.planet) || (c.rule && o.rule === c.rule))
        ),
    );
    list.push(n);
    this.s.changes = list;
    this.g.T = t + 1;
    this.last = t;
    this.send({ type: 'changes', list, from: t, t: t + 1 });
    this.refresh();

    return n;
  }

  undo(id) {
    const c = this.s.changes.find((o) => o.id === id);
    if (!c) {
      return;
    }

    this.s.changes = this.s.changes.filter((o) => o.id !== id);
    const t = Math.floor(this.g.T);
    this.jump = t - c.t > 30 ? { from: c.t, to: t } : null;
    this.send({ type: 'changes', list: this.s.changes, from: c.t, t });
    this.refresh();
  }

  land() {
    if (this.g.land()) {
      this.resume = this.playing;
      this.setPlay(false);
      document.body.classList.add('landed');
    }
  }

  go(i) {
    this.g.setFocus(i);
    this.send({ type: 'goto', t: Math.max(BIRTH, this.g.T), focus: Math.max(0, i) });
    this.worlds();
    this.refresh();
  }

  receive(m) {
    if (m.type === 'born') {
      this.view = null;
      this.worldKey = '';
      this.sentFocus = -1;
      this.star = m.star;
      this.end = m.end;
      return;
    }

    if (m.type === 'lineage') {
      this.lineage = m;
      if (this.card?.sp === m.id) {
        this.drawCard();
      }

      return;
    }

    if (m.type !== 'view') {
      return;
    }

    const first = !this.view;
    this.view = m;
    if (this.jump) {
      const { from, to } = this.jump;
      $('busy').hidden = false;
      $('busyText').textContent =
        this.warping !== undefined
          ? flightWords(this.s.star, true)
          : this.g.mode === 'deep'
            ? flightWords(this.s.star, false)
            : `Living through ${this.yr(to)}`;
      $('busyBar').style.width = `${clamp((m.t - from) / Math.max(1, to - from)) * 100}%`;
      if (m.done && m.t >= Math.floor(to)) {
        this.jump = null;
        this.refresh();
        if (this.richest && m.planets.length) {
          this.richest = false;
          const n = m.planets.reduce((a, b) =>
            b.green + b.animals * 0.01 > a.green + a.animals * 0.01 ? b : a,
          );
          this.wantFocus = n.i;
        }
      }
    }

    if (!this.jump) {
      $('busy').hidden = true;
    }

    if (first || m.done || performance.now() - (this.drawn || 0) > 500) {
      this.drawn = performance.now();
      this.worlds();
      this.marks();
      if (m.done && !this.playing && !this.editing) {
        this.refresh();
      }
    }
  }

  tick(dt) {
    const g = this.g;
    this.closeMapOnArrival();
    if (this.warping !== undefined) {
      this.warping += dt;
      if (this.warping > 2.4 && !this.jump && this.view?.done && g.planets) {
        this.arrive();
      }
    }

    if (this.wantFocus !== undefined && g.mode === 'orbit' && g.planets && !this.jump) {
      const f = this.wantFocus;
      this.wantFocus = undefined;
      this.go(f);
    }

    if (!isWatching(g.mode)) {
      this.story.hideWords();
    }

    if (this.s.started && this.playing && this.story.isSilent()) {
      this.waitInSilence(dt);
      return;
    }

    if (this.s.started && this.playing && !this.dragging && !this.jump) {
      const was = g.T;
      let T = g.T + this.speed * dt;
      if (g.mode === 'map' || g.mode === 'deep') {
        g.T = T;
        this.last = T;
        this.hum();
        return;
      }

      if (T >= BIRTH && this.view) {
        T = Math.min(T, this.view.t + Math.max(1.99, this.speed * 0.3));
        const n = Math.floor(T);
        if (n !== this.asked) {
          this.asked = n;
          this.send({ type: 'goto', t: n, focus: Math.max(0, g.focus) });
        }
      }

      g.T = T;
      this.tellStory(was, T);
    }

    const from = this.last,
      to = g.T;
    if (this.view && !this.jump && this.playing && to > from) {
      for (const e of this.view.events) {
        if (e.t >= from && e.t < to && isToldAt(e, g.focus)) {
          this.tellEvent(e);
        }
      }
    }

    this.last = to;
  }

  tellEvent({ kind, planet, t, text }) {
    const world = this.g.planets[planet];
    const isElsewhere = world && planet !== this.g.focus;
    this.toast(isElsewhere ? `${world.name}: ${text}` : text, this.yr(t), {
      kind,
      action: world && { label: 'View', run: () => this.viewPlanet(planet) },
    });
  }

  hum() {
    const now = this.g.T + this.off,
      C = this.g.chart;
    if (now - (this.heard || 0) < 0 || !this.heard) {
      this.heard = now;
    }

    const was = this.heard;
    this.heard = now;

    this.tellGalaxyLife(was, now);

    const born = C.stars.find((star) => star.born > was && star.born <= now);
    if (born && C.level === 'stars') {
      this.sound?.moment();
      this.messages.gather('born', born, (stars) => ({
        ...bornWords(stars),
        action: { label: 'View', run: () => this.viewStar(stars.at(-1)) },
      }));
    }
  }

  tellGalaxyLife(from, to) {
    const galaxy = this.galaxyOnRibbon;
    if (galaxy) {
      eventsBetween(galaxy, from, to).forEach(({ text }) =>
        this.toast(text, `${galaxy.name} galaxy`, {
          action: { label: 'View', run: () => this.viewGalaxy(galaxy) },
        }),
      );
    }
  }

  after(dt) {
    this.hud = (this.hud || 0) - dt;
    this.inspector.tick(dt);
    this.labels();
    this.showPlace(this.placeName || '', dt);
    this.showSituation();
    if (!document.body.classList.contains('void') && !document.body.classList.contains('quiet')) {
      this.tape.draw(Math.min(dt, 0.1));
    }

    if (this.hud > 0) {
      return;
    }

    this.hud = 0.2;
    this.plates = [...document.querySelectorAll(PLATES)].map((plate) =>
      plate.getBoundingClientRect(),
    );

    if (this.marked !== this.galaxyOnRibbon?.key) {
      this.marks();
    }

    const g = this.g,
      p = this.planet,
      T = g.T;
    $('age').textContent = this.yr(T);
    g.shift = this.off;
    if (g.mode === 'ship' && g.focus !== this.sentFocus && !(this.jump && this.passing)) {
      this.sentFocus = g.focus;
      this.send({ type: 'goto', t: Math.max(BIRTH, g.T), focus: g.focus });
      this.worlds();
      this.refresh();
    }

    $('era').textContent = this.eraText();
    this.watchStar(T);

    const kindNow = this.dead ? leftover(this.s.star) : starKind(this.s.star);
    const landed = g.mode === 'ground' || g.mode === 'flight';
    document.body.classList.toggle('landed', landed);
    document.body.classList.toggle('early', T < BIRTH && g.mode !== 'deep');
    const deep = g.mode === 'deep',
      V = g.voyage;
    const map = g.mode === 'map',
      star = map ? g.chart.sel : null;
    document.body.classList.toggle('mapping', map);
    document.body.classList.toggle('warping', g.mode === 'warp');
    document.body.classList.toggle('eyes', g.mode === 'ground' && g.view.dist < 1.3);
    document.body.classList.toggle('panelled', !!this.open);
    $('zoom').hidden = !(g.mode === 'ground' || g.mode === 'ship' || deep || map);
    $('zoom').lastElementChild.hidden = g.mode === 'ship' || deep;
    const C = g.chart,
      level = map && C.level,
      gal = map && (level === 'universe' ? C.gsel : C.g);
    const isClose = IN_SPACE.includes(this.situation);
    $('levels').hidden = !(map || isClose);
    for (const b of $('levels').children) {
      b.classList.toggle('on', b.dataset.l === (map ? level : 'ship'));
    }

    this.placeName = deep
      ? V.ratio > 1.5
        ? 'Between galaxies'
        : 'Open space'
      : map
        ? level === 'stars'
          ? star.name
          : `${gal.name} galaxy`
        : g.mode === 'warp'
          ? 'Between the stars'
          : p
            ? p.name
            : T < BIRTH
              ? 'The universe'
              : placeWords(this.star ?? this.s.star, this.s.cfg);
    const seen = map && this.s.systems[star.id],
      now = T + this.off,
      state = map && starState(star, now),
      age = map && Math.round(now - star.born);
    const gas = p && p.kind === 'gas',
      host = p && p.host >= 0 && g.planets[p.host];
    $('facts').textContent =
      deep || this.isAtHelmOnMap
        ? V.ratio > 1.5
          ? `${V.gal.name} galaxy is behind you`
          : `${V.gal.name} galaxy`
        : gas
          ? `Gas giant, ${((n) => `${n} moon${n === 1 ? '' : 's'}`)(g.planets.filter((q) => q.host === p.i).length)}. There is no ground to land on`
          : map && level !== 'stars'
            ? `${C.about(gal)}. ${V.isIn(gal) ? 'You are in this galaxy.' : 'You have not been here.'} ${level === 'galaxy' ? 'Click anywhere in it to look closer.' : 'Click a galaxy to read about it.'}`
            : map
              ? `${state === 'forming' ? `${starKind(star)} forming. Born in ${-age} million years.` : state === 'dead' ? deathWords(star, star.id === 'home' ? this.s.home : systemOf(star)) : `${starKind(star)}, ${this.tally(star.id === 'home' ? this.s.home : systemOf(star))}${state === 'new' ? `, born only ${age} million years ago` : ''}.`} ${visitWords(star, { isHere: isWayBack(this, star), visit: seen })}`
              : g.mode === 'warp'
                ? ''
                : p
                  ? `${host ? `Moon of ${host.name}. ` : ''}${degrees(p.T)} average, ${p.press < 0.01 ? 'almost no air' : `${p.press.toFixed(p.press < 10 ? 2 : 0)} bar of air`}, ${p.sea > -5 && p.T < 450 ? `${Math.round(p.oceanShare * 100)}% ocean` : 'no ocean'}${p.animalKinds ? `, ${p.animalKinds} animal and ${p.plantKinds} plant species` : p.plantKinds ? `, ${p.plantKinds} plant species` : ''}`
                  : T < BIRTH
                    ? ''
                    : `${kindNow}, ${this.dead && g.planets.length ? `${g.planets.filter((q) => !q.lost).length} worlds left in the dark` : this.tally(this.s.cfg)}. In ${g.skyDef?.inside ? `the ${g.skyDef.inside}` : ZONE_NAMES[g.skyDef?.zone] || 'space'}`;
    const s = g.mode === 'ground' && g.sky(),
      w = g.place();
    $('local').textContent =
      s && w
        ? `${w.biome}. ${w.isCave ? '' : `${skyName(s)}, `}${degrees(s.T)}. ${String(Math.floor(g.hour())).padStart(2, '0')}:${String(Math.floor((g.hour() % 1) * 60)).padStart(2, '0')}`
        : '';
    const isBound = this.isInShip && !!g.sail.auto,
      free = (this.isInShip && !isBound) || this.isAtHelmOnMap,
      ahead = free ? aheadOf(this, this.ahead) : null,
      over =
        g.mode === 'ship' &&
        free &&
        p &&
        !gas &&
        g.alt < p.radius * 3.2 &&
        !(this.inspector.isOpen && ahead?.key === this.inspector.target?.key);
    this.ahead = over ? null : ahead;
    $('act').hidden =
      !this.ahead &&
      !isBound &&
      (gas ||
        deep ||
        !(g.mode === 'ground' || map || over || (g.mode === 'orbit' && p && !g.travel)));
    $('act').textContent = isBound
      ? 'Stop'
      : this.ahead
        ? `Fly to ${this.ahead.name}`
        : map && level === 'galaxy'
          ? 'See its stars'
          : map && level === 'universe'
            ? `Enter ${gal.name}`
            : map
              ? isWayBack(this, star)
                ? 'Go closer'
                : `Fly to ${star.name}`
              : g.mode === 'ground'
                ? 'Take off'
                : 'Land here';
    $('act').dataset.key = this.isInShip || map ? 'Enter' : 'T';
    $('act').className =
      isBound ||
      g.mode === 'ground' ||
      (map && level === 'stars' && !this.ahead && isWayBack(this, star))
        ? ''
        : 'hot';
    $('fly').hidden = !(
      map ||
      deep ||
      g.mode === 'ship' ||
      (g.mode === 'orbit' && T >= BIRTH && !g.travel)
    );
    $('fly').textContent =
      g.mode === 'orbit' ? 'Fly the ship' : g.opt.ship ? 'Hide ship' : 'Show ship';
    $('fly').className = g.mode === 'orbit' && !p ? 'hot' : '';
    $('newborn').hidden = !(map && level === 'stars');

    if (g.mode === 'ship' && g.alt) {
      $('local').textContent =
        `${Math.round(Math.abs(g.sail.speed)).toLocaleString('en')} m/s, ${g.alt < 9999 ? `${Math.round(g.alt).toLocaleString('en')} m` : `${Math.round(g.alt / 1000)} km`} above ${p?.name ?? this.star.name}${g.sail.auto ? `. Flying to ${this.bound()}` : ''}`;
    }

    if (deep) {
      const A = g.sail.auto,
        v = Math.abs(g.sail.speed) * LIGHT_YEARS;
      $('local').textContent =
        `${v < 10 ? 'Drifting' : `${Math.round(v / 10) * 10 >= 1e4 ? `${Math.round(v / 1000)} thousand` : Math.round(v / 10) * 10} light years/second`}${A ? `. Flying to ${this.bound()}, ${farWords(A.gal ? V.farAway(A.gal) : V.away(A.star))}` : ''}`;
    }

    if (this.isListingStars) {
      this.nearby();
    }

    const touch =
      (g.mode === 'ground' || g.mode === 'ship' || deep || map) &&
      matchMedia('(pointer:coarse)').matches;
    this.touch?.show(touch);
    for (const [id, text] of Object.entries(padLabels(this.situation))) {
      this.touch?.label(id, text);
    }

    if (!landed && this.wasLanded) {
      if (this.resume) {
        this.setPlay(true);
      }

      this.pick(null);
    }

    this.wasLanded = landed;
    if (this.live && this.open && this.tab === 'Weather') {
      this.live();
    }
  }

  bound() {
    const A = this.g.sail.auto;

    if (!A) {
      return '';
    }

    return A.gal ? `${A.gal.name} galaxy` : (A.star ?? this.g.planets?.[A.i] ?? this.s.star).name;
  }

  get isListingStars() {
    const { mode, planets } = this.g;

    return mode === 'deep' || (mode === 'ship' && (!this.isListingPlanets || !planets?.length));
  }

  listPlanets(isWanted) {
    this.isListingPlanets = isWanted;
    this.worldKey = '';
    this.worlds();
    this.nearby();
  }

  listTabs() {
    if (this.g.mode !== 'ship' || !this.g.planets?.length) {
      return null;
    }

    const tab = (textContent, isPlanets) =>
      el('button', {
        class: this.isListingStars === isPlanets ? '' : 'on',
        textContent,
        onclick: () => this.listPlanets(isPlanets),
      });

    return el('div', { class: 'tabs' }, tab('Stars', false), tab('Planets', true));
  }

  nearby() {
    if (!this.isListingStars) {
      return;
    }

    const { auto } = this.g.sail,
      goal = auto?.star?.id ?? auto?.gal?.key,
      list = nearList(this),
      key = `${this.g.mode}|stars|${list.map((row) => row.key).join()}|${goal}`,
      box = $('worlds');
    if (key === this.worldKey) {
      box.querySelectorAll('small').forEach((small, i) => {
        if (small.textContent !== list[i].words) {
          small.textContent = list[i].words;
        }
      });
      return;
    }

    this.worldKey = key;
    box.classList.remove('many');
    box.replaceChildren(
      ...[
        this.listTabs(),
        ...list.map(({ key: id, thing, name, words, color, hasPlanets }, i) =>
          el(
            'button',
            {
              class: goal === id ? 'on' : '',
              'data-key': i + 1,
              onclick: () => this.sailTo(thing),
            },
            el('i', { class: hasPlanets ? 'ringed' : '', style: `background:${color}` }),
            name,
            el('small', { textContent: words }),
          ),
        ),
      ].filter(Boolean),
    );
  }

  labels() {
    const box = $('labels'),
      g = this.g;
    if (g.mode === 'map') {
      const C = g.chart,
        now = g.T + this.off,
        all = [],
        put = (at, text, cls, up, rank) => {
          const s = g.project(at);
          if (s && s.x > 0 && s.x < g.size.w && s.y > 0 && s.y < g.size.h - UNDER_TIME_BAR) {
            all.push({
              x: up ? s.x : s.x + 12,
              y: up ? s.y - up : s.y - 11,
              text,
              cls,
              isCentered: up > 0,
              rank,
            });
          }
        },
        v = (q) => C.center.clone().set(q.x, q.y, q.z);
      if (C.level === 'universe') {
        const above = C.isShipOut ? ABOVE_THE_SHIP : this.plateUp(C.here.g);
        put(g.voyage.placeInView, 'You are here', 'you', above, -2);

        const near = C.galaxies
          .map((q) => ({ q, at: C.gpos(q) }))
          .map((o) => ({ ...o, d: o.at.distanceTo(C.far.center) }))
          .sort((a, b) => a.d - b.d)
          .slice(0, 60);
        for (const { q, at, d } of near) {
          if (q.born > now) {
            continue;
          }

          if (!this.inspector.isNaming(q.key)) {
            put(at, q.name, 'gal', 0, d);
          }
        }
      } else if (C.level === 'galaxy') {
        if (C.g.key === C.here.g) {
          put(v(C.here), 'You are here', 'you', 44, -2);
        }

        put(v({ x: 0, y: 0, z: 0 }), 'The core', 'core', 0, 0);
        for (const s of Object.values(this.s.systems)) {
          if (s.star.g === C.g.key && s.star.id !== C.here.id) {
            put(v(s.star), s.star.name, 'seen', 0, 1);
          }
        }
      } else {
        if (C.isShipOut && C.here.g === C.g.key) {
          put(v(C.here), 'You are here', 'you', ABOVE_THE_SHIP, -2);
        }

        for (const q of C.clouds) {
          if (Math.hypot(q.x - C.center.x, q.z - C.center.z) < 60) {
            put(v(q), q.name, 'cloud', 0, 6);
          }
        }

        for (const q of C.stars) {
          const st = starState(q, now),
            here = q.id === C.here.id;
          if (st === 'unborn') {
            continue;
          }

          const s = g.project(v(q));
          if (!s || (s.d > 50 && !here && q !== C.sel)) {
            continue;
          }

          if (here) {
            put(v(q), 'You are here', 'you', this.plateUp(q.id), -2);
          }

          if (this.inspector.isNaming(q.id) || here) {
            continue;
          }

          const special = { hole: 8, pulsar: 8, twin: 8, red: 20, hyper: 20 }[q.kind] ?? 0,
            note = LABEL_NOTES[st];
          put(
            v(q),
            note ? `${q.name} (${note})` : q.name,
            this.s.systems[q.id] ? 'seen' : note ? st : '',
            0,
            s.d - special,
          );
        }
      }

      this.writeLabels(all, 23);
      return;
    }

    if (g.mode === 'ground' && g.opt.labels && g.view.dist > 70) {
      const s = g.project(g.me);
      while (box.childElementCount > 1) {
        box.lastChild.remove();
      }

      if (!box.childElementCount) {
        box.append(el('span'));
      }

      const e = box.firstChild;
      e.className = 'you';
      if (e.textContent !== 'You') {
        e.textContent = 'You';
      }

      e.style.display = s ? '' : 'none';
      if (s) {
        e.style.transform = `translate(calc(${s.x}px - 50%),${s.y - 42 - 400 / s.d}px)`;
      }

      return;
    }

    if (g.mode === 'ground' && g.opt.labels && g.caves.views.size) {
      this.writeLabels(caveLabels(g, g.size.h * UNDER_THE_ACTIONS), 23);
      return;
    }

    const sail = g.mode === 'ship' && g.lowness < 0.5,
      deep = g.mode === 'deep',
      V = g.voyage;
    if (!g.opt.labels || !(deep || ((g.mode === 'orbit' || sail) && g.planets && g.T >= BIRTH))) {
      if (box.childElementCount) {
        box.replaceChildren();
      }

      return;
    }

    const all = [],
      put = (s, x, text, cls, rank) => {
        if (s && s.x > 0 && s.x < g.size.w && s.y > 0 && s.y < g.size.h) {
          const isGoal = cls.includes('pick');
          all.push({
            x: isGoal ? s.x : s.x + x,
            y: isGoal ? s.y - ABOVE_THE_GOAL : s.y - 12,
            text,
            cls,
            rank,
            isCentered: isGoal,
          });
        }
      },
      discs = [];
    if (!deep) {
      g.planets.forEach((p, i) => {
        if (p.lost || g.planetPos(p).length() < (g.sun?.size || 0)) {
          return;
        }

        const s = g.screen(g.planetPos(p));
        if (!s) {
          return;
        }

        const r = (700 * p.radius) / s.d;
        discs.push([s.x, s.y, r]);
        if (i !== g.focus && !this.inspector.isNaming(`${this.s.star.id} ${i}`)) {
          put(
            s,
            8 + r,
            sail ? `${p.name}, ${Math.round(s.d / 1000)} km` : p.name,
            '',
            (p.host >= 0 ? 1e3 : 0) + i - 1e4,
          );
        }
      });
    }

    if (deep || sail) {
      const now = g.T + this.off,
        A = g.sail.auto,
        out = deep && V.ratio > 1.15,
        S = this.s.systems;
      if (!deep) {
        const s = g.screen(new g.pos.constructor());
        if (s) {
          discs.push([s.x, s.y, (900 * (g.sun?.size || 7000)) / s.d]);
        }
      }

      if (!out) {
        let named = 0;
        V.around()
          .slice(0, 160)
          .forEach(({ q, d }) => {
            const goal = A?.star?.id === q.id,
              s = V.see(q);
            if (
              !s ||
              (named > MOST_NAMED_STARS && !goal) ||
              this.inspector.isNaming(q.id) ||
              isCovered(s, discs)
            ) {
              return;
            }

            named += s.x > 0 && s.x < g.size.w && s.y > 0 && s.y < g.size.h ? 1 : 0;
            put(
              s,
              12,
              goal ? `${q.name}, ${farWords(d)}` : q.name,
              `star ${goal ? 'pick' : S[q.id] ? 'seen' : starState(q, now)}`,
              goal ? -2e4 : d,
            );
          });
      }

      if (out || A?.gal) {
        g.chart.galaxies
          .filter(
            (q) => q.born <= now && (out || q.key === A.gal.key) && !this.inspector.isNaming(q.key),
          )
          .map((q) => ({ q, d: V.farAway(q) }))
          .sort((a, b) => a.d - b.d)
          .slice(0, 16)
          .forEach(({ q, d }) => {
            const goal = A?.gal?.key === q.key;
            put(
              V.seeGalaxy(q),
              14,
              goal ? `${q.name}, ${farWords(d)}` : q.name,
              goal ? 'pick' : 'gal',
              goal ? -2e4 : d,
            );
          });
      }
    }

    this.discs = discs;
    this.writeLabels(all, 25);
  }

  plateUp(key) {
    return 44 + this.inspector.liftOver(key);
  }

  writeLabels(all, most) {
    const box = $('labels'),
      placed = withoutOverlap(all, {
        most,
        taken: [...this.inspector.boxes(), ...(this.plates ?? [])],
        width: this.g.size.w,
      });
    while (box.childElementCount < placed.length) {
      box.append(el('span'));
    }

    while (box.childElementCount > placed.length) {
      box.lastChild.remove();
    }

    placed.forEach(({ x, y, text, cls, isCentered }, i) => {
      const e = box.children[i];
      if (e.className !== cls) {
        e.className = cls;
      }

      if (e.textContent !== text) {
        e.textContent = text;
      }

      e.style.display = '';
      e.style.transform = isCentered
        ? `translate(calc(${x}px - 50%),${y}px)`
        : `translate(${x}px,${y}px)`;
    });
  }

  tone(p) {
    return p.kind === 'gas'
      ? `hsl(${p.look.bands[0][0] * 360} 60% 66%)`
      : p.magma > 0.2
        ? '#ff6a2b'
        : p.ice > 0.7
          ? '#dcecf5'
          : p.green > 0.2
            ? '#7fae5a'
            : p.sea > -5
              ? '#4d86b8'
              : p.press > 3
                ? '#dcb06a'
                : '#a97a5c';
  }

  watchStar(now) {
    const isDead = Boolean(this.end) && now > this.end;
    if (isDead === this.dead) {
      return;
    }

    this.dead = isDead;
    this.worlds();
  }

  worlds() {
    const g = this.g;
    if (!g.planets || this.isListingStars) {
      return;
    }

    const key = `${g.mode === 'ship'}|${g.focus}|${g.planets
      .map((p) => p.name + p.stage + this.tone(p) + p.lost)
      .join()}${this.dead}`;
    if (key === this.worldKey) {
      return;
    }

    this.worldKey = key;
    $('worlds').classList.toggle('many', g.planets.length > 6);
    $('worlds').replaceChildren(
      ...[this.listTabs()].filter(Boolean),
      el(
        'button',
        { class: g.focus < 0 ? 'on' : '', onclick: () => this.go(-1) },
        el('i', { style: `background:${dotOf(this.s.star.kind)}` }),
        this.star?.name || 'Star',
        el('small', { textContent: this.dead ? leftover(this.s.star) : starKind(this.s.star) }),
      ),
      ...g.planets
        .map((p, i) =>
          p.lost
            ? null
            : el(
                'button',
                {
                  class: `${i === g.focus ? 'on' : ''} ${p.host >= 0 ? 'moon' : ''}`,
                  ...this.numberKey(p),
                  onclick: () => this.go(i),
                },
                el('i', { style: `background:${this.tone(p)}` }),
                p.name,
                el('small', {
                  textContent:
                    p.kind === 'gas' ? 'Gas giant' : p.magma > 0.2 ? 'Molten' : STAGES[p.stage],
                }),
              ),
        )
        .filter(Boolean),
    );

    const isMoved = this.shownFocus !== g.focus;
    this.shownFocus = g.focus;
    if (isMoved) {
      $('worlds').querySelector('.on')?.scrollIntoView({ inline: 'center', block: 'nearest' });
    }
  }

  get galaxyOnRibbon() {
    return this.g.mode === 'map' ? this.g.chart.galaxyInView : null;
  }

  lifeOf(galaxy) {
    return eventsOf(galaxy).map((event) => ({ ...event, t: event.t - this.off }));
  }

  marks() {
    this.marked = this.galaxyOnRibbon?.key;
    if (this.galaxyOnRibbon) {
      this.list = this.lifeOf(this.galaxyOnRibbon);
      return;
    }

    const mine = (e) =>
        e.planet < 0 ||
        (this.focus < 0 ? e.kind !== 'hit' && e.kind !== 'fire' : e.planet === this.focus),
      P = this.g.planets || [];
    this.list = [
      ...this.captions
        .filter(({ mark }) => mark)
        .map(({ time, mark, title }) => ({
          t: Math.max(this.first, time - 1),
          kind: mark,
          text: title(this.names),
        })),
      ...(this.view?.events || []).filter(mine).map((e) => ({
        t: e.t,
        kind: e.kind,
        text: this.focus < 0 && e.planet >= 0 ? `${P[e.planet]?.name}: ${e.text}` : e.text,
      })),
      ...this.s.changes.map((c) => ({ t: c.t, kind: 'you', text: `You: ${this.nameChange(c)}` })),
    ];
    if (this.end && !this.list.some((m) => Math.abs(m.t - this.end) < 2)) {
      this.list.push({
        t: this.end,
        kind: 'end',
        text: `${this.star?.name || 'The star'} dies here. Time goes on`,
      });
    }
  }

  teach(lesson) {
    const { text, small } = lesson(matchMedia('(pointer:coarse)').matches);

    this.toast(text, small);
  }

  toast(text, small, { kind, action } = {}) {
    this.sound?.moment(kind);
    this.messages.show({ text, small, kind, action });
  }

  toggle(on = !this.open) {
    this.open = on;
    $('panel').hidden = !on;
    $('open').querySelector('span').textContent = on ? 'Close' : 'Customize';
    $('open').setAttribute('aria-label', on ? 'Close' : 'Customize');
    $('open').setAttribute('aria-expanded', on);
    if (on) {
      this.inspector.close();
      this.draw();
    }
  }

  refresh() {
    if (this.open && ['Time', 'Planet', 'Life'].includes(this.tab)) {
      this.draw(true);
    }

    this.marks();
  }

  slide(name, value, min, max, step, show, done, moving) {
    const out = el('output', { textContent: show(value) }),
      id = `r${name.replace(/\W/g, '')}`;
    const input = el('input', {
      type: 'range',
      id,
      min,
      max,
      step,
      value,

      oninput: (e) => {
        this.editing = true;
        out.textContent = show(+e.target.value);
        moving?.(+e.target.value);
      },

      onchange: (e) => {
        this.editing = false;
        done?.(+e.target.value);
      },
    });
    input.min = min;
    input.max = max;
    input.step = step;
    input.value = value;

    return el('div', { class: 'row' }, el('label', { htmlFor: id, textContent: name }), out, input);
  }

  flip(name, on, set) {
    return el(
      'label',
      { class: 'flip' },
      name,
      el('input', { type: 'checkbox', checked: on, onchange: (e) => set(e.target.checked) }),
    );
  }

  keys(...list) {
    return el(
      'div',
      { class: 'keys' },
      ...list.map(([t, f, c]) => el('button', { textContent: t, onclick: f, class: c || '' })),
    );
  }

  draw(keep) {
    const y = $('sheet').scrollTop;
    for (const b of $('tabs').children) {
      const on = b.textContent === this.tab;
      b.classList.toggle('on', on);
      b.setAttribute('aria-selected', on);
    }

    this.live = null;
    $('sheet').replaceChildren(...this[`tab${this.tab}`]().flat().filter(Boolean));
    $('sheet').scrollTop = keep ? y : 0;
  }

  need() {
    if (this.planet?.kind === 'gas') {
      return [
        el('p', {
          textContent: 'This is a gas giant: no ground, no sea, no life. Pick one of its moons.',
        }),
        this.keys(
          ...this.g.planets
            .filter((q) => q.host === this.focus)
            .map((q) => [
              q.name,
              () => {
                this.go(q.i);
                this.draw();
              },
            ]),
        ),
      ];
    }

    if (this.g.planets?.length === 0) {
      return [
        el('p', { textContent: 'This star has no planets. Pick a star with a ring on the map.' }),
        this.keys(['See the stars from far', () => this.openMap(), 'hot']),
      ];
    }

    return this.planet
      ? null
      : [
          el('p', { textContent: 'Pick a planet first.' }),
          this.keys(
            ...(this.g.planets || [])
              .filter((p) => !p.lost)
              .map((p) => [
                p.name,
                () => {
                  this.go(p.i);
                  this.draw();
                },
              ]),
          ),
        ];
  }

  tabTime() {
    const jump = (n) => () => this.travel(this.g.T + n),
      go = el('input', {
        type: 'number',
        id: 'goAge',
        min: this.off,
        step: 1,
        value: Math.floor(this.g.T + this.off),

        onkeydown: (e) => {
          if (e.key === 'Enter') {
            this.travel(+e.target.value - this.off);
          }
        },
      });
    const ev = (this.view?.events || [])
      .filter((e) => this.focus < 0 || e.planet === this.focus || e.planet < 0)
      .slice(-160)
      .reverse();

    return [
      el('h3', { textContent: 'Travel in time' }),
      this.slide(
        'Speed',
        clamp(paceBack(this.speed), 0, 100),
        0,
        100,
        1,
        (v) => {
          const s = paceOf(v);

          return `${s < 10 ? s.toFixed(1) : Math.round(s)} million years / s`;
        },
        null,
        (v) => {
          this.speed = paceOf(v);
          this.pace();
        },
      ),
      this.keys(
        ['−1000', jump(-1000)],
        ['−100', jump(-100)],
        ['−10', jump(-10)],
        ['+10', jump(10)],
        ['+100', jump(100)],
        ['+1000', jump(1000)],
        ['+10,000', jump(10000)],
        ['+1 trillion', jump(1000000)],
      ),
      this.end
        ? this.keys(
            ['Just before the star dies', () => this.travel(this.end - 420)],
            ['After it dies', () => this.travel(this.end + 60)],
          )
        : null,
      el(
        'label',
        { class: 'field' },
        el('span', { textContent: 'Go to an age, in million years' }),
        go,
      ),
      this.keys(
        ['Go', () => this.travel(+go.value - this.off), 'hot'],
        [
          this.off ? 'The star explodes' : 'Big bang',
          () => {
            const start = this.off ? 800 : 0.01;

            this.travel(start);
            Object.assign(this, startingPace(start));
            this.setPlay(true);
            this.pace();
            this.tellMoment(start);
          },
        ],
        ['Planets form', () => this.travel(1001)],
      ),
      this.s.changes.length ? el('h3', { textContent: 'Your changes to history' }) : null,
      this.s.changes.length
        ? el(
            'ul',
            { class: 'list' },
            ...this.s.changes
              .slice()
              .reverse()
              .map((c) =>
                el(
                  'li',
                  {},
                  el(
                    'button',
                    { onclick: () => this.travel(c.t) },
                    el('b', { textContent: this.nameChange(c) }),
                    el('small', { textContent: `${c.t + this.off} M` }),
                  ),
                  el('button', { class: 'x', textContent: 'Undo', onclick: () => this.undo(c.id) }),
                ),
              ),
          )
        : null,
      el('h3', { textContent: this.planet ? `History of ${this.planet.name}` : 'History' }),
      ev.length
        ? el(
            'ul',
            { class: 'list' },
            ...ev.map((e) =>
              el(
                'li',
                {},
                el(
                  'button',
                  { onclick: () => this.travel(e.t + 1) },
                  el('b', {
                    textContent:
                      (this.focus < 0 && e.planet >= 0
                        ? `${this.g.planets[e.planet].name}: `
                        : '') + e.text,
                  }),
                  el('small', { textContent: `${e.t + this.off} M` }),
                ),
              ),
            ),
          )
        : el('p', { textContent: 'Nothing big has happened yet. Let time run.' }),
    ];
  }

  nameChange(c) {
    const p = this.g.planets?.[c.planet]?.name || '';
    if (c.rule) {
      return `${RULES.find((r) => r[0] === c.rule)[1]} set to ${RULES.find(
        (r) => r[0] === c.rule,
      )[5](c.value)}`;
    }

    if (c.set) {
      if (c.set === 'magnet') {
        return `${p}: magnetic field ${c.value ? 'on' : 'off'}`;
      }

      const d = PLANET.find((r) => r[0] === c.set);
      return `${p}: ${d[1].toLowerCase()} ${d[5](d[6] ? d[6](c.value) : c.value)}`;
    }

    return `${p}: ${
      {
        asteroid: 'asteroid',
        volcano: 'supervolcano',
        plague: 'plague',
        sterilize: 'all life removed',
        seedlife: 'life planted',
        release: `${c.name || 'new species'} released`,
      }[c.act]
    }`;
  }

  tabPlanet() {
    const no = this.need();
    if (no) {
      return no;
    }

    const p = this.planet,
      i = this.focus;
    const act = (a, value) => () => {
      const o = { planet: i, act: a, value };
      if (a === 'asteroid') {
        const u = this.g.pos.clone().normalize();
        if (this.g.mode === 'ground') {
          u.applyAxisAngle(this.g.ground.heading, 0.25);
        }

        o.dir = u.toArray();
      }

      this.change(o);
      this.setPlay(this.g.mode !== 'ground');
    };

    return [
      el('p', {
        textContent: 'Changes begin at this moment in time. Let time run to see the planet answer.',
      }),
      ...PLANET.map(([k, name, a, b, st, show, to, from]) =>
        this.slide(name, clamp(to ? to(Math.max(p[k], 1e-9)) : p[k], a, b), a, b, st, show, (v) =>
          this.change({ planet: i, set: k, value: from ? from(v) : v }),
        ),
      ),
      this.flip('Magnetic field (protects the air)', p.magnet, (v) =>
        this.change({ planet: i, set: 'magnet', value: v }),
      ),
      el('h3', { textContent: 'Disasters' }),
      this.keys(
        ['Small asteroid', act('asteroid', 0.35)],
        ['Giant asteroid', act('asteroid', 0.9)],
        ['Melt the planet', act('asteroid', 1)],
        ['Supervolcano', act('volcano', 0.9)],
        ['Plague', act('plague', 0.6)],
      ),
      el('h3', { textContent: 'Life' }),
      this.keys(
        ['Plant life', act('seedlife', 1), 'hot'],
        ['Remove all life', act('sterilize', 1)],
      ),
    ];
  }

  tabWeather() {
    const o = this.g.weather.opt,
      V = this.g.opt,
      ground = this.g.mode === 'ground',
      now = el('p', {});
    this.live = () => {
      const s = this.g.sky();
      now.textContent =
        ground && s
          ? `${skyName(s)}, ${degrees(s.T)}, wind ${(s.wind * 38).toFixed(0)} km/h`
          : 'Land on a planet to stand in its weather.';
    };
    this.live();

    return [
      el('h3', { textContent: 'Sky' }),
      now,
      this.keys(
        ...SKIES.map((s) => [
          s[0].toUpperCase() + s.slice(1),
          () => {
            o.sky = s;
            this.draw(true);
          },
          o.sky === s ? 'on' : '',
        ]),
      ),
      this.slide(
        'Clouds',
        V.clouds,
        0,
        2,
        0.05,
        (v) => `${v.toFixed(2)} ×`,
        null,
        (v) => {
          V.clouds = v;
          o.clouds = v;
        },
      ),
      this.slide(
        'Wind',
        o.wind,
        0,
        3,
        0.05,
        (v) => `${v.toFixed(2)} ×`,
        null,
        (v) => {
          o.wind = v;
        },
      ),
      el('h3', { textContent: 'Day and night' }),
      this.slide(
        'Time of day',
        this.g.hour(),
        0,
        24,
        0.1,
        (v) =>
          `${String(Math.floor(v % 24)).padStart(2, '0')}:${String(Math.floor((v % 1) * 60)).padStart(2, '0')}`,
        null,
        (v) => {
          if (this.planet) {
            this.g.setHour(v);
          }
        },
      ),
      this.slide(
        'Speed of the day',
        V.daySpeed,
        0,
        30,
        0.5,
        (v) => `${v.toFixed(1)} ×`,
        null,
        (v) => {
          V.daySpeed = v;
        },
      ),
    ];
  }

  tabLife() {
    const no = this.need();
    if (no) {
      return no;
    }

    const p = this.planet,
      L = this.g.life;
    if (!L || L.planet !== this.focus) {
      return [el('p', { textContent: 'Reading the planet…' })];
    }

    if (!L.species.length) {
      return [
        el('p', {
          textContent:
            p.stage > 0
              ? `${STAGES[p.stage]} live here, too small to see. Let time run.`
              : 'Nothing lives here yet. Let time run, or plant life in the Planet tab.',
        }),
      ];
    }

    const dead = this.showDead,
      kinds = this.showPlants ? 'plant' : 'animal',
      list = L.species
        .filter((s) => s.kind === kinds && (dead ? s.died != null : s.died == null))
        .sort((a, b) => (dead ? b.died - a.died : b.n - a.n)),
      shown = list.slice(0, 60);

    return [
      this.keys(
        [
          'Animals',
          () => {
            this.showPlants = false;
            this.draw();
          },
          kinds === 'animal' ? 'on' : '',
        ],
        [
          'Plants',
          () => {
            this.showPlants = true;
            this.draw();
          },
          kinds === 'plant' ? 'on' : '',
        ],
        [
          'Alive',
          () => {
            this.showDead = false;
            this.draw();
          },
          dead ? '' : 'on',
        ],
        [
          'Extinct',
          () => {
            this.showDead = true;
            this.draw();
          },
          dead ? 'on' : '',
        ],
      ),
      el('p', {
        textContent: `${list.length} ${kinds} species ${dead ? 'are gone' : 'live here now'}${list.length > 60 ? ', newest 60 shown' : ''}.`,
      }),
      el(
        'ul',
        { class: 'list' },
        ...shown.map((s) =>
          el(
            'li',
            {},
            el(
              'button',
              { onclick: () => this.pick(s.id) },
              el('img', { alt: '', src: this.face(s.kind, s.last, s.id) }),
              el('b', { textContent: s.name }),
              el('small', {
                textContent:
                  kinds === 'plant' ? GENES.plant[0][2](s.last[0]) : kilos(massOf(s.last[0])),
              }),
            ),
          ),
        ),
      ),
    ];
  }

  face(kind, genes, id) {
    const key = kind + id + Array.from(genes, (v) => Math.round(v * 12)).join();
    if (!this.faces.has(key)) {
      if (this.faces.size > 260) {
        this.faces.delete(this.faces.keys().next().value);
      }

      this.faces.set(key, this.g.portrait(kind, genes, id));
    }

    return this.faces.get(key);
  }

  tabCreate() {
    const m = this.make,
      g = m[m.kind],
      names = m.kind === 'animal' ? ANIMAL : PLANT,
      img = el('img', { class: 'face', alt: 'Your creature', src: this.g.portrait(m.kind, g, 7) });
    const redraw = () => {
      clearTimeout(this.wait);
      this.wait = setTimeout(() => {
        img.src = this.g.portrait(m.kind, g, 7);
      }, 60);
    };
    const release = () => {
      if (!this.planet) {
        this.toast('Pick a planet first');
        return;
      }

      let region;
      if (this.g.mode === 'ground') {
        const u = this.g.pos.clone().normalize();
        region = nearest(regions, [u.x, u.y, u.z]);
      }

      const water = g[m.kind === 'animal' ? AG.habitat : PG.habitat] < 0.5;
      if (region !== undefined && this.g.life && this.g.life.env.land[region] < 0.3 !== water) {
        region = undefined;
      }

      this.change({
        planet: this.focus,
        act: 'release',
        kind: m.kind,
        genes: Array.from(g),
        region,
        name: m.name.trim() || undefined,
      });
      this.toast(
        `${m.name.trim() || 'Your species'} lives on ${this.planet.name}`,
        'Now evolution decides what happens',
      );
    };

    return [
      this.keys(
        [
          'Animal',
          () => {
            m.kind = 'animal';
            this.draw();
          },
          m.kind === 'animal' ? 'on' : '',
        ],
        [
          'Plant',
          () => {
            m.kind = 'plant';
            this.draw();
          },
          m.kind === 'plant' ? 'on' : '',
        ],
        [
          'Surprise me',
          () => {
            for (let i = 0; i < g.length; i++) {
              g[i] = Math.random();
            }

            g[m.kind === 'animal' ? AG.habitat : PG.habitat] = Math.random() < 0.8 ? 1 : 0;
            this.draw(true);
          },
        ],
      ),
      img,
      el(
        'label',
        { class: 'field' },
        el('span', { textContent: 'Name' }),
        el('input', {
          type: 'text',
          id: 'speciesName',
          maxLength: 24,
          value: m.name,

          oninput: (e) => {
            m.name = e.target.value;
          },
        }),
      ),
      this.keys(['Release into the world', release, 'hot']),
      ...GENES[m.kind].map(([k, name, show]) => {
        const i = names.indexOf(k);

        return this.slide(
          name,
          g[i],
          0,
          1,
          k === 'legs' ? 0.25 : 0.01,
          show || ((v) => `${Math.round(v * 100)}%`),
          null,
          (v) => {
            g[i] = v;
            redraw();
          },
        );
      }),
    ];
  }

  tabUniverse() {
    const c = this.s.home,
      d =
        this.draft ||
        (this.draft = {
          seed: c.seed,
          planets: c.planets,
          starMass: c.starMass,
          kind: c.kind || 'sun',
        }),
      R = this.view?.rules || {};
    const seed = el('input', {
      type: 'text',
      id: 'seed',
      value: d.seed,
      maxLength: 40,

      oninput: (e) => {
        d.seed = e.target.value;
      },
    });
    const born = () => {
      this.s.cfg = {
        ...DEFAULTS,
        seed: d.seed || 'nothing',
        planets: d.planets,
        starMass:
          d.kind === 'sun' ? d.starMass : (KINDS[d.kind].mass[0] + KINDS[d.kind].mass[1]) / 2,
        kind: d.kind,
      };
      this.s.home = this.s.cfg;
      this.s.star = homeStar(this.s.home);
      this.g.spot = { cfg: this.s.home, star: this.s.star };
      this.s.systems = {};
      this.s.changes = [];
      this.faces.clear();
      this.pick(null);
      this.jump = null;
      this.asked = 0;
      this.passing = false;
      if (this.g.mode === 'deep') {
        this.g.voyage.unboard();
        this.g.mode = 'cosmic';
        this.g.ship.group.visible = false;
      }

      this.g.adrift = false;
      this.g.shift = 0;
      this.g.T = 0.01;
      this.g.focus = -1;
      this.last = 0;
      Object.assign(this, startingPace(0));
      this.pace();
      this.send({ type: 'new', cfg: this.s.cfg, changes: [] });
      this.setPlay(true);
      this.toggle(false);
    };
    const trips = Object.values(this.s.systems).filter((o) => o.star.id !== this.s.star.id);

    return [
      el('h3', { textContent: 'Stars' }),
      el('p', {
        textContent: 'There is no last planet. A star with a ring on the map has its own.',
      }),
      this.keys(['See the stars from far', () => this.openMap(), 'hot']),
      trips.length
        ? el(
            'ul',
            { class: 'list' },
            ...trips.map((o) =>
              el(
                'li',
                {},
                el(
                  'button',
                  { onclick: () => this.depart(o.star) },
                  el('b', { textContent: o.star.name }),
                  el('small', {
                    textContent: isAlone(o.cfg)
                      ? starKind(o.star)
                      : `${starKind(o.star)}, ${o.living} with life`,
                  }),
                ),
              ),
            ),
          )
        : null,
      el('h3', { textContent: 'New universe' }),
      el('p', { textContent: 'The same seed always makes the same universe.' }),
      el('label', { class: 'field' }, el('span', { textContent: 'Seed (any word)' }), seed),
      el('p', { textContent: 'What kind of star do you start at?', style: 'margin-bottom:4px' }),
      this.keys(
        ...Object.entries(KINDS)
          .filter(([, { isAlwaysAlone }]) => !isAlwaysAlone)
          .map(([k, v]) => [
            v.name,
            () => {
              d.kind = k;
              this.draw(true);
            },
            d.kind === k ? 'on' : '',
          ]),
      ),
      this.slide(
        'Planets at the first star',
        d.planets,
        2,
        12,
        1,
        (v) => v,
        null,
        (v) => {
          d.planets = v;
        },
      ),
      d.kind !== 'sun'
        ? null
        : this.slide(
            'Size of the first star',
            d.starMass,
            0.6,
            1.5,
            0.02,
            (v) => `${v.toFixed(2)} × Sun`,
            null,
            (v) => {
              d.starMass = v;
            },
          ),
      el('p', {
        textContent: 'Big stars burn hot and die young. Small stars are dim and live long.',
      }),
      this.keys(
        ['Big bang', born, 'hot'],
        [
          'Random seed',
          () => {
            d.seed = Math.random().toString(36).slice(2, 8);
            seed.value = d.seed;
          },
        ],
      ),
      el('h3', { textContent: 'Laws of nature' }),
      el('p', { textContent: 'These start at this moment in time.' }),
      ...RULES.map(([k, name, a, b, st, show]) =>
        this.slide(name, R[k] ?? DEFAULTS[k], a, b, st, show, (v) =>
          this.change({ rule: k, value: v }),
        ),
      ),
    ];
  }

  tabView() {
    const o = this.g.opt,
      s = (k, name, a, b, st, show, then, suit) =>
        this.slide(
          name,
          o[k],
          a,
          b,
          st,
          show,
          then
            ? (v) => {
                o[k] = v;
                then();
              }
            : null,
          (v) => {
            if (!then) {
              o[k] = v;
            }

            if (suit) {
              this.g.paintSuit();
            }
          },
        ),
      x = (v) => `${v.toFixed(2)} ×`;

    return [
      el('h3', { textContent: 'Picture' }),
      this.flip('Lower detail by itself when slow', o.auto, (v) => {
        o.auto = v;
      }),
      s(
        'quality',
        'Sharpness',
        0.4,
        1.5,
        0.05,
        (v) => `${Math.round(v * 100)}%`,
        () => this.g.resize(),
      ),
      s('drawFar', 'Terrain detail', 0.5, 1.6, 0.05, x),
      s('fov', 'Field of view', 40, 100, 1, (v) => `${v}°`),
      s('exposure', 'Brightness', 0.4, 2.2, 0.05, x),
      s('bloom', 'Glow', 0, 2.5, 0.05, x),
      this.flip('Shadows', o.shadows, (v) => {
        o.shadows = v;
      }),
      this.flip('Planet names', o.labels, (v) => {
        o.labels = v;
      }),
      this.flip('Orbit lines', o.orbits, (v) => {
        o.orbits = v;
      }),
      ...this.soundFields(),
      el('h3', { textContent: 'Camera' }),
      this.keys(...VIEWS.map((v) => [v[0], () => this.g.setView(v[1])])),
      el('h3', { textContent: 'Your ship' }),
      s(
        'hull',
        'Hull color',
        0,
        1,
        0.01,
        (v) => (v < 0.01 ? 'White' : `${Math.round(v * 360)}°`),
        null,
        true,
      ),
      s('trim', 'Trim color', 0, 1, 0.01, (v) => `${Math.round(v * 360)}°`, null, true),
      s('shipSpeed', 'Engine power', 0.2, 5, 0.1, x),
      el('h3', { textContent: 'Your astronaut' }),
      s(
        'suit',
        'Suit color',
        0,
        1,
        0.01,
        (v) => (v < 0.01 ? 'White' : `${Math.round(v * 360)}°`),
        null,
        true,
      ),
      s('stripe', 'Stripe color', 0, 1, 0.01, (v) => `${Math.round(v * 360)}°`, null, true),
      s('size', 'Size', 0.5, 6, 0.1, x),
      s('walk', 'Walking and flying speed', 0.3, 6, 0.1, x),
      s('gravity', 'Your gravity', 0.1, 2, 0.05, x),
      this.flip('Light at night and in deep water', o.lamp, (v) => {
        o.lamp = v;
      }),
      el('h3', { textContent: 'Living things near you' }),
      s('plants', 'Plants', 0, 2, 0.05, x, () => {
        this.g.floraDirty = true;
      }),
      s('animals', 'Animals', 0, 90, 1, (v) => v),
      s('animalSpeed', 'Animal pace', 0, 3, 0.05, x),
      this.keys(['Show all keys', () => this.run('guide')]),
    ];
  }

  pick(sp, one) {
    if (sp == null) {
      this.card = null;
      $('card').hidden = true;
      return;
    }

    this.inspector.close();
    this.card = { sp, one };
    this.lineage = null;
    this.send({ type: 'lineage', planet: this.focus, id: sp });
    this.drawCard();
  }

  drawCard() {
    const s = this.g.life?.species.find((o) => o.id === this.card.sp);
    if (!s) {
      return;
    }

    const genes = this.card.one?.g || s.last,
      animal = s.kind === 'animal',
      list = GENES[s.kind],
      names = animal ? ANIMAL : PLANT,
      a = this.card.one;
    const about = animal
      ? `${genes[AG.diet] > 0.65 ? 'Hunter' : genes[AG.diet] < 0.35 ? 'Plant eater' : 'Eats anything'}, ${kilos(massOf(genes[AG.size]))}. ${s.died != null ? `Died out ${this.yr(s.died)} after the big bang.` : `Lives in ${s.spread} of 162 regions.`}`
      : `${genes[PG.habitat] > 0.5 ? 'Land' : 'Water'} plant, ${GENES.plant[0][2](genes[0])} tall.`;
    const mood =
      a &&
      {
        walk: 'Wandering',
        idle: 'Looking around',
        graze: 'Eating',
        flee: 'Running away',
        hunt: 'Hunting',
        rest: 'Sleeping',
      }[a.mode];
    const chain = this.lineage?.id === s.id ? this.lineage.chain : null;
    $('card').hidden = false;
    $('cardSheet').replaceChildren(
      ...[
        el('button', { class: 'close', textContent: 'Close', onclick: () => this.pick(null) }),
        el('h3', { textContent: s.name }),
        el('p', { textContent: about }),
        a
          ? el('p', {
              textContent: `This one: ${a.dead ? 'dead' : mood.toLowerCase()}, energy ${Math.round(a.energy * 100)}%, ${a.grow < 1 ? 'young' : a.age > 0.85 ? 'old' : 'adult'}`,
            })
          : null,
        el('img', { class: 'face', alt: s.name, src: this.face(s.kind, genes, s.id) }),
        ...list.map(([k, name, show]) => {
          const v = genes[names.indexOf(k)];

          return el(
            'div',
            { class: 'gene' },
            el('span', { textContent: name }),
            el('i', {}, el('b', { style: `width:${v * 100}%` })),
            el('span', { textContent: show ? show(v) : `${Math.round(v * 100)}%` }),
          );
        }),
        chain
          ? el('p', {
              textContent:
                chain.length > 1
                  ? `Ancestors, ${chain.length - 1} species back`
                  : 'The first of its line',
              class: 'ancestors',
            })
          : null,
        chain && chain.length > 1
          ? el(
              'div',
              { class: 'line' },
              ...chain
                .slice(0, 14)
                .map((c) =>
                  el(
                    'figure',
                    {},
                    el('img', { alt: c.name, src: this.face(c.kind, c.genes, c.id) }),
                    c.name,
                    el('small', { textContent: `${c.born + this.off} M` }),
                  ),
                ),
            )
          : null,
        this.keys([
          'Edit a copy',
          () => {
            this.make.kind = s.kind;
            this.make[s.kind] = Float32Array.from(genes);
            this.make.name = '';
            this.tab = 'Create';
            this.toggle(true);
          },
        ]),
      ].filter(Boolean),
    );
  }

  study(x, y) {
    const g = this.g;
    if (g.mode !== 'ground' || !g.fauna) {
      return false;
    }

    const a =
      x === undefined && g.view.dist > 1.3
        ? g.fauna.list
            .filter((q) => !q.dead)
            .sort((a, b) => a.pos.distanceTo(g.me) - b.pos.distanceTo(g.me))
            .find((q) => q.pos.distanceTo(g.me) < 40)
        : g.fauna.pick(g.pos, g.ray(x ?? g.size.w / 2, y ?? g.size.h / 2));
    if (a) {
      this.pick(a.sp, a);
    }

    return !!a;
  }

  input() {
    const c = $('view'),
      g = this.g,
      pts = new Map();
    let moved = 0,
      pinch = 0;
    const lock = () => document.pointerLockElement === c;
    c.addEventListener('pointerdown', (e) => {
      c.focus();
      pts.set(e.pointerId, { x: e.clientX, y: e.clientY });
      moved = 0;
      try {
        c.setPointerCapture(e.pointerId);
      } catch {
        // a finger already lifted cannot be captured
      }
    });
    c.addEventListener('pointermove', (e) => {
      if (lock()) {
        g.look.x += e.movementX;
        g.look.y += e.movementY;
        return;
      }

      const p = pts.get(e.pointerId);
      this.inspector.point(
        !p && e.pointerType === 'mouse' && !this.photo.isOpen
          ? { x: e.clientX, y: e.clientY }
          : null,
      );
      if (!p) {
        return;
      }

      const dx = e.clientX - p.x,
        dy = e.clientY - p.y;
      p.x = e.clientX;
      p.y = e.clientY;
      moved += Math.abs(dx) + Math.abs(dy);
      if (pts.size === 2) {
        const [a, b] = [...pts.values()],
          d = Math.hypot(a.x - b.x, a.y - b.y);
        if (pinch) {
          if (this.photo.isOpen) {
            this.photo.zoom(d / pinch);
          } else if (g.mode === 'ground') {
            g.zoom(pinch / d);
          } else if (g.mode === 'map') {
            this.zoomMap(pinch / d);
          } else if (g.mode === 'ship' || g.mode === 'deep') {
            this.zoomShip(pinch / d);
          } else {
            g.orbit.wantDist *= pinch / d;
          }
        }

        pinch = d;
        return;
      }

      const k = g.mode === 'ground' ? (g.view.dist > 1.3 ? 1 : 1.6) : 1;
      g.look.x += dx * k;
      g.look.y += dy * k;
    });
    c.addEventListener('pointerleave', () => this.inspector.point(null));
    const up = (e) => {
      const had = pts.delete(e.pointerId);
      if (pts.size < 2) {
        pinch = 0;
      }

      if (!had || moved > 8 || e.type === 'pointercancel' || this.photo.isOpen) {
        return;
      }

      const x = lock() ? g.size.w / 2 : e.clientX,
        y = lock() ? g.size.h / 2 : e.clientY;
      if (g.mode === 'ground') {
        if (this.study(x, y)) {
          return;
        }

        if (g.view.dist > 1.3) {
          g.walkTo(x, y);
          return;
        }

        if (e.pointerType === 'mouse' && !lock()) {
          try {
            c.requestPointerLock()?.catch?.(() => {});
          } catch {
            // the browser may refuse the lock; dragging still looks round
          }
        }

        return;
      }

      if (g.mode === 'map' && g.chart.level === 'galaxy') {
        this.diveAt(x, y);
        return;
      }

      if (!this.inspector.tap({ x, y }) && g.mode !== 'map') {
        this.inspector.close();
      }
    };
    c.addEventListener('pointerup', up);
    c.addEventListener('pointercancel', up);
    c.addEventListener(
      'wheel',
      (e) => {
        e.preventDefault();
        const z = Math.exp(clamp(e.deltaY, -120, 120) * 0.0022);
        if (this.photo.isOpen) {
          this.photo.zoom(1 / z);
        } else if (g.mode === 'ground') {
          g.zoom(z);
          if (lock() && g.view.want > 1.3) {
            document.exitPointerLock();
          }
        } else if (g.mode === 'map') {
          this.zoomMap(z);
        } else if (g.mode === 'ship' || g.mode === 'deep') {
          this.zoomShip(z);
        } else if (g.mode === 'orbit') {
          if (g.focus < 0 && e.deltaY > 0 && g.orbit.dist > g.span * 3.9) {
            this.openMap();
            return;
          }

          g.orbit.wantDist *= Math.exp(clamp(e.deltaY, -120, 120) * 0.0016);
          if (g.focus >= 0 && g.orbit.wantDist > g.span * 1.2) {
            this.go(-1);
          }
        }
      },
      { passive: false },
    );
  }

  diveAt(x, y) {
    const g = this.g,
      C = g.chart,
      d = g.ray(x, y),
      t = -g.pos.y / d.y;
    if (t > 0) {
      const p = g.pos.clone().addScaledVector(d, t);
      if (Math.hypot(p.x, p.z) < C.g.R * 1.04) {
        C.dive(p);
      }
    }

    this.hud = 0;
  }

  pressKey(e) {
    const g = this.g;
    if (
      /^(INPUT|SELECT|TEXTAREA)$/.test(e.target.tagName) &&
      e.target.type !== 'range' &&
      e.target.type !== 'checkbox'
    ) {
      return;
    }

    if (e.ctrlKey || e.metaKey || this.photo.isShowing) {
      return;
    }

    const key = e.code;
    if (e.target.tagName === 'BUTTON' && (key === 'Space' || key === 'Enter')) {
      return;
    }

    if (e.target.type === 'range' && key.startsWith('Arrow')) {
      return;
    }

    if (!this.s.started) {
      if (key === 'Space' || key === 'Enter') {
        e.preventDefault();
        this.begin();
      }

      return;
    }

    if (!this.photo.isOpen || LOOK_KEYS.includes(key)) {
      g.keys.add(key);
    }

    if (['Space', 'ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight'].includes(key)) {
      e.preventDefault();
    }

    if (e.repeat) {
      return;
    }

    const shortcut = shortcutFor(key, {
      situation: this.situation,
      isPanelOpen: !!this.open,
      isGuideOpen: this.guide.isOpen,
      isTwice: key === 'Space' && this.isSpaceTwice(),
    });
    if (shortcut) {
      this.run(shortcut.command, shortcut.number);
    }
  }
}
export { lerp };
