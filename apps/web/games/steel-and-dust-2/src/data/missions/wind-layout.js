// a zone's `wind`: gusts that push whoever stands in the open, toward +x, or toward -x where its
// `strength` (px a tick) is below nothing, every `period` ticks for `gust` ticks after `warn` ticks
// of warning (heard as its `sound`, if it has one), except in its `cover` spans ([from, to] from its
// left wall, behind a wall or a rock) and on ground lower than `above` over the road, where one is
// given: a tunnel under a windy walk is calm. A `strength` of 0 blows no gusts of its own, but its
// covers shelter from a boss's gale
export function layoutWind(wind, left) {
  return { ...wind, cover: (wind.cover ?? []).map(([from, to]) => [left + from, left + to]) };
}
