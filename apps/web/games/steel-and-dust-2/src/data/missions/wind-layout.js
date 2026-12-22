// a zone's `wind`: gusts that push whoever stands in the open toward +x, every `period` ticks for
// `gust` ticks after `warn` ticks of warning, `strength` px a tick, except in its `cover` spans
// ([from, to] from its left wall, behind a wall or a rock)
export function layoutWind(wind, left) {
  return { ...wind, cover: (wind.cover ?? []).map(([from, to]) => [left + from, left + to]) };
}
