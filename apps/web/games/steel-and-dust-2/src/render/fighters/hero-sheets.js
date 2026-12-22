import { HERO_THEMES } from '../../art/hero-themes.js';
import { heroById } from '../../data/heroes.js';
import { loadHeroSprites } from './hero-sprites.js';

// a Shade's strips load the first time it is asked for: the picked one, or one whose echo or
// carved soldier is still on the road after the run went on as another
export function heroSheetFor(view, id) {
  const hero = heroById(id);
  if (!view.heroSheets[hero.id]) {
    const sheet = loadHeroSprites({ ...view.loaders, hero, theme: HERO_THEMES[hero.id] });
    // the sheet fills in as its strips load, so it is tagged, not copied
    sheet.heroId = hero.id;
    view.heroSheets[hero.id] = sheet;
  }

  return view.heroSheets[hero.id];
}

// only the picked Shades' strips are kept, the player's and a partner's: when a pick changes,
// every other Shade's are let go
export function keepPickedHeroes(view, ids) {
  const picked = ids.map((id) => heroById(id).id);
  const kept = picked.join(',');
  if (view.heroKept === kept) {
    return;
  }

  view.heroKept = kept;
  for (const other of Object.keys(view.heroSheets)) {
    if (!picked.includes(other)) {
      delete view.heroSheets[other];
    }
  }

  for (const id of picked) {
    heroSheetFor(view, id);
  }
}

export function createHeroSheets(view) {
  view.heroSheets = {};
  view.heroKept = null;
}
