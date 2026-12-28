import { heroById } from '../../data/heroes.js';
import { DEMO_HEROES, hasDemos } from '../../data/move-demos/index.js';
import { MOVE_ORDER, TECHNIQUE_ORDER } from '../../data/move-list.js';
import { heroMoves, styleOf } from '../../data/styles/index.js';
import { WEAPONS } from '../../data/weapons/index.js';
import { shownWeapon } from '../../data/weapons/own-weapon.js';
import { heroTabs } from './demo-page.js';
import { touchWords } from './key-label.js';
import { moveDemosHtml } from './move-demos.js';
import { moveNotes, ultimateNotes } from './move-notes.js';

export const weaponShown = (hero, picked) => (hero.keepsWeapon ? hero.weapon : picked);

// a hero who keeps his own weapon has one moveset, so there is no weapon to choose
function weaponTabs(selected, hero) {
  if (hero.keepsWeapon) {
    return '';
  }

  const tabs = Object.entries(WEAPONS)
    .map(
      ([id, weapon]) =>
        `<button type="button" data-w="${id}" aria-selected="${id === selected}">${weapon.name}</button>`,
    )
    .join('');

  return `<div class="tabs" id="wTabs">${tabs}</div>`;
}

function weaponSummary(weapon) {
  const breaks =
    weapon.durability === Infinity ? '' : ` Breaks after <b>${weapon.durability} hits</b>.`;

  return `<p class="wmeta"><b>${weapon.name}.</b> ${weapon.description}${breaks}</p>`;
}

function styleSummary(heroId) {
  const style = styleOf(heroId);
  const hero = heroById(heroId);
  const where = hero.keepsWeapon ? '' : ' on every weapon';
  const techniques = TECHNIQUE_ORDER.map((id) => style.techniques[id].name).join(', ');

  return `<p class="wmeta"><b>${hero.name}: ${style.name}.</b> ${style.summary} Own techniques${where}: ${techniques}.</p>`;
}

const rowHtml = ({ input, name, damage, tags }) =>
  `<tr><td>${input}</td><td>${name}</td><td class="num">${damage}</td><td>${tags || '–'}</td></tr>`;

function movesTable({ heroId, weaponId, touch }) {
  const moves = heroMoves(heroId, weaponId);
  const rows = [...MOVE_ORDER, ...TECHNIQUE_ORDER].map((id) => moveNotes(id, moves[id], touch));
  const header =
    '<thead><tr><th>Input</th><th>Move</th><th style="text-align:right">Dmg</th><th>Notes</th></tr></thead>';
  const body = [...rows, ultimateNotes(heroId, touch)].map(rowHtml).join('');

  return `<table class="moves">${header}<tbody>${body}</tbody></table>`;
}

const triesHtml = (combos, touch) =>
  combos.map((combo) => `<p class="try"><b>TRY</b>${touchWords(combo, touch)}</p>`).join('');

// the player's own hero is there to choose too, even while his moves are not played out yet
const heroesToShow = (ownHero) => (hasDemos(ownHero.id) ? DEMO_HEROES : [ownHero, ...DEMO_HEROES]);

export function movesHtml({ weaponId: picked, heroId, ownHeroId = heroId, demoId, touch }) {
  const hero = heroById(heroId);
  const weaponId = weaponShown(hero, picked);
  const weapon = shownWeapon(hero, weaponId);

  const heroes = heroTabs(heroesToShow(heroById(ownHeroId)), heroId);
  const tabs = heroes + weaponTabs(weaponId, hero);
  const summary = styleSummary(heroId) + weaponSummary(weapon);
  const tries = triesHtml(styleOf(heroId).tryCombos ?? weapon.tryCombos, touch);

  return hasDemos(heroId)
    ? tabs + moveDemosHtml({ heroId, weaponId, demoId, touch }) + summary + tries
    : tabs + summary + movesTable({ heroId, weaponId, touch }) + tries;
}
