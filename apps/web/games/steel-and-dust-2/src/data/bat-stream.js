// a flurry of the bat stream, in ticks: every flame leans and a few bats cross first (`warn`), then the
// stream pours over from right to left (`lasts`), then the light comes back (`clear`)
export const BAT_STREAM = {
  warn: 78,
  lasts: 170,
  clear: 110,
  // its last bats set out this long before it ends, so a flurry that is to go on longer has to know
  // by then
  ending: 116,
  // how far it moves whoever stands in the open, a tick: under half of a hero's first step
  push: 0.55,
  // a raider is never pushed as fast as he walks, however heavy he is
  raiderShare: 0.55,
  // the push and the dark come and go over these, never at once
  pushRise: 36,
  pushFall: 24,
  darkRise: 46,
  darkFall: 52,
  lean: 26,
};

// what a zone's `fires` are made of: how far from its foot its flame burns (`flame`), how far to
// each side it shelters (`round`). A `lantern` only shines: no one is out of the stream under it
export const FIRE_KINDS = {
  bowl: { flame: 28, round: 40 },
  // the small bowls between the five towers, and the low one before the great tower
  pedestal: { flame: 28, round: 40 },
  altar: { flame: 26, round: 40 },
  torch: { flame: 38, round: 28 },
  sconce: { flame: 17, round: 28 },
  hearth: { flame: 6, round: 30 },
  lantern: { flame: -22, round: 0 },
};

// how high over or under a fire's own floor a fighter may stand and still be in its round
export const FIRE_REACH = 36;

// the cloud a clay smoke pot leaves where it breaks
export const SMOKE_CLOUD = { ticks: 180, width: 88, grow: 24, fade: 44, drift: 0.12 };
