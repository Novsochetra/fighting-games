import { COLORS } from '../../art/colors.js';
import { FX_COLORS } from '../../art/fx-colors.js';

const LIGHTS = { [COLORS.white]: FX_COLORS.blowWhite, [COLORS.gold]: FX_COLORS.blowGold };

// how a raider's own frame takes the colour of a blow, or of the ice: whole raiders are laid in it flat. One as
// great as a boss would be a hole in the picture, so he may keep his lines and feathers (`flash.lit`) and
// only stand in its light
export function bodyLook({ def }, tint) {
  if (!tint || !def.flash?.lit) {
    return { tint };
  }

  return LIGHTS[tint] ? { tint: LIGHTS[tint], lit: true } : { tint, relief: true };
}

const TELL_WASH = 0.55;

// and how he glows in the last ticks before his own blow
export const tellLook = ({ def }) =>
  def.flash?.lit
    ? { tint: FX_COLORS.tellGlow, lit: true, alpha: 1 }
    : { tint: FX_COLORS.telegraph, alpha: TELL_WASH };
