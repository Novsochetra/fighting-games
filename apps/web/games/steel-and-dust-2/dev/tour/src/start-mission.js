// a mission starts as a saved run for one player does: Continue asks who plays, Start sets its road up
// and the Shade picked starts it, so the tour plays the real menus' way in
export function startMission({ game, act }, missionIndex, heroId) {
  const { score, coins, continues, ultMeter } = game;
  game.checkpoint = {
    mission: missionIndex,
    score,
    coins,
    playTime: 1,
    continues,
    lives: 3,
    ultMeter,
  };

  act('continueSaved');
  act('startPlayers');
  act(`hero-${heroId}`);
}
