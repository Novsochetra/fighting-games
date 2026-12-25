import { leanBeside } from '../../view/lean.js';
import { actionsFor } from './actions.js';
import { nearestTo } from './aim.js';
import { factsOf } from './facts.js';
import { createInfoPanel } from './info-panel.js';
import { boxesOf, createReticles, hasRoomForTag, liftOver } from './reticles.js';
import { chooseOnMap, isGone, pickedOnMap } from './selection.js';
import { placeOf, thingsInView } from './targets.js';

const REFRESH = 0.25;
const PLACES_TO_LOOK = ['map', 'orbit', 'ship', 'deep'];

export class Inspector {
  constructor({ ui, find }) {
    this.ui = ui;
    this.view = find('view');
    this.reticles = createReticles(find('reticles'));
    this.panel = createInfoPanel(find('info'), {
      onClose: () => this.close(),
      onAct: (action) => this.act(action),
    });
    this.isOpen = false;
    this.pointer = null;
    this.hovered = null;
    this.picked = null;
    this.framed = [];
    this.wait = 0;
  }

  get target() {
    const { g: game } = this.ui;

    return game.mode === 'map' ? pickedOnMap(game) : this.picked;
  }

  open(target) {
    const { ui } = this;
    ui.pick(null);
    ui.toggle(false);
    if (ui.g.mode === 'map') {
      chooseOnMap(ui.g, target);
    }

    this.picked = target;
    this.isOpen = true;
    this.mark();
    this.refreshSoon();
  }

  close() {
    this.isOpen = false;
    this.picked = null;
    this.panel.hide();
    this.mark();
  }

  mark() {
    this.view.ownerDocument.body.classList.toggle('informed', this.isOpen);
  }

  act({ run }) {
    run();
    this.refreshSoon();
  }

  refreshSoon() {
    this.wait = 0;
    this.ui.hud = 0;
  }

  point(place) {
    this.pointer = place;
  }

  aimAt(point) {
    const { ui } = this;

    return nearestTo(
      point,
      thingsInView(ui).map((target) => ({ target, place: placeOf(ui, target) })),
    );
  }

  tap(point) {
    const target = this.aimAt(point);
    if (!target) {
      return false;
    }

    if (this.isOpen && target.key === this.target?.key) {
      this.act(actionsFor(this.ui, target)[0]);
    } else {
      this.open(target);
    }

    return true;
  }

  isNaming(key) {
    return this.framed.some(({ isNamed, target }) => isNamed && target.key === key);
  }

  liftOver(key) {
    const framed = this.framed.find(({ target }) => target.key === key);

    return framed ? liftOver(framed) : 0;
  }

  boxes() {
    return this.framed.flatMap(boxesOf);
  }

  tick(dt) {
    const { ui } = this;
    const isLooking = PLACES_TO_LOOK.includes(ui.g.mode);
    if (this.isOpen && (!isLooking || !this.target || isGone(ui, this.target))) {
      this.close();
    }

    ui.g.leanWanted = leanBeside({ isCovered: this.isOpen, screen: ui.g.size });
    this.wait -= dt;
    if (this.wait <= 0) {
      this.wait = REFRESH;
      this.refresh();
    }

    this.drawFrames(isLooking);
  }

  refresh() {
    const { target, ui } = this;
    this.hovered = this.pointer && this.aimAt(this.pointer);
    this.view.classList.toggle('aimed', Boolean(this.hovered));

    if (this.isOpen) {
      this.panel.show({
        key: target.key,
        info: factsOf(ui, target),
        actions: actionsFor(ui, target),
      });
    }
  }

  see(target, isPicked) {
    const place = target && placeOf(this.ui, target);
    if (!place) {
      return null;
    }

    const seen = { target, place, isPicked };

    return { ...seen, isNamed: hasRoomForTag(seen, this.ui.g.size) };
  }

  seeAhead(framed) {
    const { ahead } = this.ui;
    const isFramed = framed.some((seen) => seen && seen.target.key === ahead?.key);

    return isFramed ? null : this.see(ahead, false);
  }

  drawFrames(isLooking) {
    const { hovered, target, ui } = this;
    const isPicked = isLooking && target && (this.isOpen || ui.g.mode === 'map');
    const picked = isPicked ? this.see(target, true) : null;
    const isOther = isLooking && !(picked && hovered?.key === target.key);
    const over = isOther ? this.see(hovered, false) : null;

    const next = isLooking ? this.seeAhead([picked, over]) : null;

    this.reticles.showPicked(picked);
    this.reticles.showHovered(over);
    this.reticles.showAhead(next);
    this.framed = [picked, over, next].filter(Boolean);
  }
}
