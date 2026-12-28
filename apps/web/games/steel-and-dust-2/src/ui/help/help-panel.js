import { clamp } from '../../lib/math.js';
import { firstTab, HELP_PAGES, helpPage } from './help-pages.js';
import { rosterRow } from './help-roster.js';

const START = { page: 'hub', tab: null, heroId: null, demo: null };

const pickers = (ui) => ({
  page: (page) => ({ ...START, page, tab: firstTab(page, ui) }),
  helpHero: (heroId) => ({ page: 'hero', tab: firstTab('hero', ui), heroId, demo: null }),
  helpTab: (tab) => ({ tab, demo: null }),
  demo: (demo) => ({ demo }),
});

const rosterColumns = (body) =>
  getComputedStyle(body.querySelector('.help-cards')).gridTemplateColumns.split(' ').length;

class HelpPanel {
  constructor({ title, tabs, body, demoStage, audio, ...services }) {
    Object.assign(this, { title, tabs, body, demoStage, audio, services });
    this.state = { ...START };
    this.picks = pickers(services.ui);
    this.select = () => {};
  }

  pick(button) {
    const key = Object.keys(this.picks).find((name) => button.dataset[name]);

    if (!key) {
      return;
    }

    const list = this.body.querySelector('.demo-list');
    const scrolled = key === 'demo' ? list.scrollTop : 0;

    Object.assign(this.state, this.picks[key](button.dataset[key]));
    this.build();

    if (scrolled) {
      this.body.querySelector('.demo-list').scrollTop = scrolled;
    }

    this.select(this.landing());
    this.audio.sfx('ui');
  }

  landing() {
    return (
      this.body.querySelector('[aria-pressed="true"]') ??
      this.tabs.querySelector('[aria-selected="true"]') ??
      this.body.querySelector('button')
    );
  }

  leave() {
    Object.assign(this.state, START);
    this.demoStage.clear();
  }

  backOut() {
    const { page } = this.state;
    const { parent } = HELP_PAGES[page];

    if (!parent) {
      return false;
    }

    const door =
      page === 'hero' ? `[data-help-hero="${this.shown.heroId}"]` : `[data-page="${page}"]`;

    Object.assign(this.state, { ...START, page: parent });
    this.build();
    this.select(this.body.querySelector(door));

    return true;
  }

  sideways(step) {
    const tabs = [...this.tabs.children];

    if (tabs.length === 0) {
      return false;
    }

    const open = tabs.findIndex((tab) => tab.dataset.helpTab === this.state.tab);
    const next = clamp(open + step, 0, tabs.length - 1);

    if (next !== open) {
      this.pick(tabs[next]);
    }

    return true;
  }

  // the item up or down from `index` where it is not the one beside it
  rowFrom(index, step) {
    if (this.state.page !== 'heroes') {
      return null;
    }

    const count = this.body.querySelectorAll('button').length + 1;

    return rosterRow({ index, step, columns: rosterColumns(this.body), count });
  }

  build() {
    this.shown = helpPage(this.state, this.services);

    const { title, tabs, body, heroId, demo } = this.shown;
    this.title.innerHTML = title;
    this.tabs.innerHTML = tabs;
    this.tabs.hidden = !tabs;
    this.body.innerHTML = body;

    if (demo) {
      this.demoStage.show(this.body, { heroId, demo });
    } else {
      this.demoStage.clear();
    }
  }
}

export const createHelpPanel = (parts) => new HelpPanel(parts);
