const FASTER = 1.6;
const LENS_STEP = 1.25;

function groundCommands(ui) {
  const { g: game } = ui;

  return {
    fly: () => ui.toggleFly(),
    study: () => ui.study(),
    view: () => ui.nextView(),
    takeOff: () => game.takeOff(),

    lamp() {
      game.opt.lamp = !game.opt.lamp;
      ui.messages.flash(game.opt.lamp ? 'Light on' : 'Light off');
    },
  };
}

function travelCommands(ui, find) {
  const { g: game } = ui;
  const press = (id) => !find(id).hidden && find(id).click();

  return {
    mainButton: () => press('act'),
    land: () => !find('act').hidden && ui.land(),
    ship: () => (game.mode === 'orbit' ? ui.board() : ui.toggleShip()),
    board: () => ui.board(),
    world: (number) => ui.goToNumber(number),

    map() {
      if (game.mode === 'map') {
        ui.comeToShip();
      } else if (!['warp', 'flight'].includes(game.mode)) {
        ui.openMap();
      }
    },
  };
}

function timeCommands(ui) {
  return {
    play: () => ui.setPlay(!ui.playing),
    faster: () => ui.changePace(FASTER),
    slower: () => ui.changePace(1 / FASTER),
    nextMoment: () => ui.moment(1),
    lastMoment: () => ui.moment(-1),
  };
}

function screenCommands(ui, find) {
  return {
    zoomIn: () => find('zoom').querySelector('[data-z="in"]').click(),
    zoomOut: () => find('zoom').querySelector('[data-z="out"]').click(),
    customize: () => ui.toggle(),
    tab: (number) => ui.openTab(number),
    sound: () => ui.toggleSound(),
    guide: () => ui.guide.toggle(),
    hide: () => find('view').ownerDocument.body.classList.toggle('quiet'),
    close: () => ui.closeTop(),
  };
}

const photoCommands = (ui) => ({
  photo: () => ui.photo.toggle(),
  shoot: () => ui.photo.shoot(),
  lensIn: () => ui.photo.zoom(LENS_STEP),
  lensOut: () => ui.photo.zoom(1 / LENS_STEP),
});

export const createCommands = (ui, find) => ({
  ...groundCommands(ui),
  ...travelCommands(ui, find),
  ...timeCommands(ui),
  ...screenCommands(ui, find),
  ...photoCommands(ui),
});
