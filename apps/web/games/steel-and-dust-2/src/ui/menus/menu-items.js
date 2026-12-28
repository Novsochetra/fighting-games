export function menuElement(document, id) {
  return document.getElementById(`m-${id}`);
}

function skinsItems(menu) {
  if (menu.classList.contains('editing')) {
    return [...menu.querySelectorAll('.edit-tools .layout-group:not([hidden]) button')];
  }

  return [
    ...menu.querySelectorAll('.skin-tools button'),
    ...menu.querySelectorAll('.skin-preview [data-editable]'),
  ];
}

export const playersItems = (menu) => [
  ...menu.querySelectorAll('[data-act]:not(.xbtn, [hidden])'),
  menu.querySelector('.xbtn'),
];

const ITEMS_BEFORE_BACK = {
  settings: '.setlink',
  section: '.setrow',
  heroes: '.hero-card',
  leaderboard: '.tabs button, .board-row',
  help: '.tabs button',
};

// what arrow keys and the d-pad step through in the open menu
export function navigableItems(document, top) {
  if (!top) {
    return [];
  }

  const menu = menuElement(document, top);
  const selector = ITEMS_BEFORE_BACK[top];

  if (selector) {
    return [...menu.querySelectorAll(selector), menu.querySelector('.xbtn')];
  }

  if (top === 'post') {
    const buttons = [...menu.querySelectorAll('.mbtn')].filter((button) => !button.hidden);
    return [...menu.querySelectorAll('.post-name'), ...buttons, menu.querySelector('.xbtn')];
  }

  if (top === 'players') {
    return playersItems(menu);
  }

  if (top === 'skins') {
    return skinsItems(menu);
  }

  if (['credits', 'phone', 'join'].includes(top)) {
    return [menu.querySelector('.xbtn')];
  }

  return [...menu.querySelectorAll('.mbtn')].filter((button) => !button.hidden);
}

export function tabKey(item) {
  const { tab, w: weapon, demoHero, demo } = item.dataset;

  return tab || weapon || demoHero || demo;
}

export function isSettingRow(item) {
  return item.classList.contains('setrow');
}

export function isTab(item) {
  return item.parentNode.classList.contains('tabs');
}

export function isHeroCard(item) {
  return item.classList.contains('hero-card');
}

export function isShareKeys(item) {
  return item.dataset.act === 'shareKeys';
}

export function isCenterCard(item) {
  return isHeroCard(item) && item.dataset.depth === '0';
}

export const MENU_KEYS = {
  ArrowUp: ['move', -1],
  KeyW: ['move', -1],
  ArrowDown: ['move', 1],
  KeyS: ['move', 1],
  ArrowLeft: ['adjust', -1],
  KeyA: ['adjust', -1],
  ArrowRight: ['adjust', 1],
  KeyD: ['adjust', 1],
  Enter: ['ok'],
  NumpadEnter: ['ok'],
  Space: ['ok'],
  KeyJ: ['ok'],
  Escape: ['back'],
  Backspace: ['back'],
  KeyK: ['back'],
  KeyP: ['start'],
};
