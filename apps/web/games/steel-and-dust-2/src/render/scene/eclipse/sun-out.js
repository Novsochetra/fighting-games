// how much of the sun's own light falls on the picture: none on a ride through a shaft
export function sunOut({ game, backdrop }) {
  const { exit } = game.stage ?? {};
  if (exit?.phase !== 'ride') {
    return 1;
  }

  return backdrop.rides?.[exit.art]?.openAir ? 1 : 0;
}
