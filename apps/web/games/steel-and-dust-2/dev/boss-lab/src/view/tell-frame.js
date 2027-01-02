function tellPicture({ strip, holds }) {
  return holds ? `${strip} · the game holds it for ${holds} ticks` : strip;
}

export function tellFrame({ tell, sounds }) {
  if (tell.strip) {
    return tellPicture(tell);
  }

  const [x, above] = tell.boss;
  const up = above > 0 ? `, ${above} high` : '';
  const heard = sounds.length ? ` · sound: ${sounds.map(({ key }) => key).join(', ')}` : '';

  return [
    `${tell.move} · pose ${tell.pose} · boss at ${x}${up}, health ${tell.bossHealth}`,
    `hero at ${tell.hero}, ${tell.heroState}, health ${tell.heroHealth.join(' and ')}${heard}`,
  ].join(' · ');
}
