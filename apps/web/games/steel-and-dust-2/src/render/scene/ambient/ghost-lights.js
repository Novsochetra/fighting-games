export function ghostAt(light, { tick, cameraX, index }) {
  const pace = 0.006 + (index % 3) * 0.002;
  const wanderX = Math.sin(tick * pace + index * 2.1) * 6;
  const wanderY = Math.sin(tick * pace * 1.7 + index) * 3;
  const glow = 0.55 + 0.45 * Math.sin(tick * 0.03 + index * 1.3);

  return {
    x: Math.round(light.x - cameraX * (light.drift ?? 1) + wanderX),
    y: Math.round(light.y + wanderY),
    glow,
  };
}

function drawGhost(painter, { x, y, glow }, [core, halo, hot]) {
  painter
    .use(halo)
    .alpha(0.22 * glow)
    .rect(x - 3, y - 2, 7, 5)
    .rect(x - 2, y - 3, 5, 7);
  painter
    .use(halo)
    .alpha(0.55 * glow)
    .rect(x - 2, y - 1, 5, 3)
    .rect(x - 1, y - 2, 3, 5);
  painter
    .use(core)
    .alpha(glow)
    .rect(x - 1, y - 1, 3, 3);
  painter.use(hot).rect(x, y, 1, 1);
}

export function drawGhostLights(painter, { effect, tick, cameraX, colors }) {
  effect.lights.forEach((light, index) => {
    drawGhost(painter, ghostAt(light, { tick, cameraX, index }), colors.ghostLights);
  });

  painter.alpha(1);
}
