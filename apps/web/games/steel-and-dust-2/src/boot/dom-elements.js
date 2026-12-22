export function findElements(document) {
  const byId = (id) => document.getElementById(id);

  return {
    app: byId('app'),
    shell: byId('shell'),
    stage: byId('stage'),
    canvas: byId('game'),
    touch: byId('touch'),
    pauseButton: byId('pauseBtn'),
    menus: byId('menus'),
    settingsSections: byId('settingsSections'),
    sectionTitle: byId('sectionTitle'),
    sectionRows: byId('sectionRows'),
    helpTabs: byId('helpTabs'),
    helpBody: byId('helpBody'),
    leaderboardList: byId('leaderboardList'),
    postPanel: byId('postPanel'),
    credits: byId('m-credits'),
    phonePair: byId('phonePair'),
    padKeys: [...document.querySelectorAll('[data-pad-key]')],
    heroStage: byId('heroStage'),
    heroList: byId('heroList'),
  };
}
